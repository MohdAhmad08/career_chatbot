# rag_pipeline.py — PDF ingestion, embeddings, FAISS vector store

import os
import pickle
from pathlib import Path
from typing import List, Optional

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

VECTORSTORE_PATH = "vectorstore"
EMBEDDINGS_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


def get_embeddings() -> HuggingFaceEmbeddings:
    """Load HuggingFace sentence-transformer embeddings."""
    return HuggingFaceEmbeddings(
        model_name=EMBEDDINGS_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


def load_pdf(pdf_path: str) -> List[Document]:
    """Load a single PDF and return LangChain Documents."""
    loader = PyPDFLoader(pdf_path)
    return loader.load()


def load_multiple_pdfs(pdf_paths: List[str]) -> List[Document]:
    """Load multiple PDFs and combine their documents."""
    all_docs = []
    for path in pdf_paths:
        try:
            docs = load_pdf(path)
            all_docs.extend(docs)
        except Exception as e:
            print(f"[WARNING] Could not load {path}: {e}")
    return all_docs


def split_documents(docs: List[Document]) -> List[Document]:
    """Split documents into chunks for embedding."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", " ", ""],
    )
    return splitter.split_documents(docs)


def build_vectorstore(docs: List[Document], embeddings: HuggingFaceEmbeddings) -> FAISS:
    """Create a FAISS vector store from documents."""
    chunks = split_documents(docs)
    if not chunks:
        raise ValueError("No text chunks to embed. Check your PDF files.")
    db = FAISS.from_documents(chunks, embeddings)
    db.save_local(VECTORSTORE_PATH)
    return db


def load_vectorstore(embeddings: HuggingFaceEmbeddings) -> Optional[FAISS]:
    """Load existing FAISS vectorstore from disk."""
    index_file = Path(VECTORSTORE_PATH) / "index.faiss"
    if index_file.exists():
        try:
            return FAISS.load_local(
                VECTORSTORE_PATH,
                embeddings,
                allow_dangerous_deserialization=True,
            )
        except Exception as e:
            print(f"[WARNING] Could not load vectorstore: {e}")
    return None


def add_documents_to_store(
    new_docs: List[Document],
    existing_db: Optional[FAISS],
    embeddings: HuggingFaceEmbeddings,
) -> FAISS:
    """Add new documents to an existing FAISS store (or create one)."""
    chunks = split_documents(new_docs)
    if existing_db is None:
        db = FAISS.from_documents(chunks, embeddings)
    else:
        new_db = FAISS.from_documents(chunks, embeddings)
        existing_db.merge_from(new_db)
        db = existing_db
    db.save_local(VECTORSTORE_PATH)
    return db


def get_retriever(db: FAISS, k: int = 5):
    """Return a retriever for similarity search."""
    return db.as_retriever(search_type="similarity", search_kwargs={"k": k})


def ingest_uploaded_pdfs(uploaded_files, save_dir: str = "uploaded_pdfs") -> FAISS:
    """
    Accept Streamlit uploaded file objects, save them, and build/update vectorstore.
    Returns the updated FAISS DB.
    """
    os.makedirs(save_dir, exist_ok=True)
    saved_paths = []

    for uploaded_file in uploaded_files:
        save_path = os.path.join(save_dir, uploaded_file.name)
        with open(save_path, "wb") as f:
            f.write(uploaded_file.read())
        saved_paths.append(save_path)

    embeddings = get_embeddings()
    docs = load_multiple_pdfs(saved_paths)

    existing_db = load_vectorstore(embeddings)
    db = add_documents_to_store(docs, existing_db, embeddings)
    return db


def similarity_search(db: FAISS, query: str, k: int = 5) -> List[Document]:
    """Direct similarity search against the vector store."""
    return db.similarity_search(query, k=k)


def vectorstore_exists() -> bool:
    """Check if a persisted vectorstore already exists."""
    return (Path(VECTORSTORE_PATH) / "index.faiss").exists()
