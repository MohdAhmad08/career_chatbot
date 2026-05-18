# utils/skill_db.py — Master skill & role database

TECH_SKILLS = [
    # Programming Languages
    "python", "java", "javascript", "typescript", "c++", "c#", "c", "go", "rust",
    "kotlin", "swift", "r", "scala", "php", "ruby", "matlab", "sql", "bash", "shell",

    # Web Development
    "html", "css", "react", "reactjs", "angular", "vue", "vuejs", "next.js", "nextjs",
    "node.js", "nodejs", "express", "django", "flask", "fastapi", "spring", "spring boot",
    "rest api", "graphql", "websocket", "tailwind", "bootstrap",

    # Data & ML
    "machine learning", "deep learning", "neural networks", "nlp", "natural language processing",
    "computer vision", "data science", "data analysis", "data engineering",
    "tensorflow", "pytorch", "keras", "scikit-learn", "sklearn", "xgboost", "lightgbm",
    "pandas", "numpy", "matplotlib", "seaborn", "plotly", "scipy",
    "hugging face", "transformers", "bert", "gpt", "llm", "langchain",
    "feature engineering", "model deployment", "mlops",

    # Cloud & DevOps
    "aws", "azure", "gcp", "google cloud", "docker", "kubernetes", "terraform",
    "ansible", "ci/cd", "github actions", "jenkins", "linux", "git", "github",
    "devops", "microservices", "serverless",

    # Databases
    "mysql", "postgresql", "mongodb", "redis", "elasticsearch", "cassandra",
    "sqlite", "oracle", "dynamodb", "firebase", "supabase",

    # AI/Generative AI
    "generative ai", "langchain", "rag", "vector database", "faiss", "chromadb",
    "pinecone", "prompt engineering", "fine-tuning", "openai", "gemini", "claude",
    "stable diffusion", "llama",

    # Data Engineering
    "spark", "hadoop", "airflow", "kafka", "etl", "data pipeline", "dbt",
    "snowflake", "databricks", "bigquery",

    # Other Tools
    "excel", "power bi", "tableau", "jira", "confluence", "agile", "scrum",
    "figma", "photoshop", "unity", "unreal engine", "opencv", "mediapipe",
    "selenium", "pytest", "junit", "postman",
]

SOFT_SKILLS = [
    "communication", "teamwork", "leadership", "problem solving", "critical thinking",
    "time management", "adaptability", "creativity", "collaboration", "presentation",
    "project management", "mentoring", "analytical", "attention to detail",
    "decision making", "conflict resolution", "emotional intelligence",
]

# Maps job roles to required tech skills
ROLE_TO_SKILLS = {
    "Data Scientist": [
        "python", "machine learning", "deep learning", "pandas", "numpy",
        "scikit-learn", "tensorflow", "pytorch", "sql", "statistics",
        "data visualization", "feature engineering", "model deployment",
    ],
    "ML Engineer": [
        "python", "machine learning", "deep learning", "mlops", "docker",
        "kubernetes", "tensorflow", "pytorch", "ci/cd", "aws", "model deployment",
        "spark", "sql", "git",
    ],
    "Data Engineer": [
        "python", "sql", "spark", "hadoop", "kafka", "airflow", "etl",
        "aws", "azure", "docker", "postgresql", "mongodb", "databricks",
    ],
    "Frontend Developer": [
        "html", "css", "javascript", "typescript", "react", "vue", "angular",
        "next.js", "tailwind", "git", "rest api", "figma",
    ],
    "Backend Developer": [
        "python", "java", "node.js", "django", "flask", "fastapi", "spring boot",
        "sql", "postgresql", "mongodb", "redis", "docker", "rest api", "git",
    ],
    "Full Stack Developer": [
        "html", "css", "javascript", "react", "node.js", "python", "django",
        "sql", "mongodb", "docker", "git", "rest api", "typescript",
    ],
    "DevOps Engineer": [
        "linux", "docker", "kubernetes", "terraform", "ansible", "ci/cd",
        "aws", "azure", "gcp", "git", "jenkins", "github actions", "python", "bash",
    ],
    "Cloud Engineer": [
        "aws", "azure", "gcp", "terraform", "docker", "kubernetes", "linux",
        "python", "networking", "security", "ci/cd",
    ],
    "AI/GenAI Engineer": [
        "python", "llm", "langchain", "rag", "openai", "gemini", "hugging face",
        "vector database", "faiss", "prompt engineering", "fine-tuning",
        "machine learning", "nlp", "docker", "fastapi",
    ],
    "Software Engineer": [
        "python", "java", "c++", "data structures", "algorithms", "git",
        "sql", "rest api", "docker", "agile", "system design",
    ],
    "Data Analyst": [
        "sql", "python", "excel", "power bi", "tableau", "pandas",
        "data visualization", "statistics", "r", "reporting",
    ],
    "NLP Engineer": [
        "python", "nlp", "bert", "transformers", "hugging face", "spacy",
        "nltk", "machine learning", "tensorflow", "pytorch", "langchain",
    ],
    "Computer Vision Engineer": [
        "python", "opencv", "deep learning", "tensorflow", "pytorch",
        "mediapipe", "image processing", "cnns", "object detection",
    ],
}

# Career learning roadmaps per role
ROLE_ROADMAP = {
    "Data Scientist": [
        "1. Master Python (NumPy, Pandas, Matplotlib)",
        "2. Learn Statistics & Probability",
        "3. Study Machine Learning (Scikit-learn)",
        "4. Dive into Deep Learning (TensorFlow/PyTorch)",
        "5. Practice on Kaggle datasets",
        "6. Learn SQL for data querying",
        "7. Explore MLOps & Model Deployment",
    ],
    "ML Engineer": [
        "1. Strong Python & Software Engineering skills",
        "2. Machine Learning fundamentals",
        "3. Deep Learning & Neural Networks",
        "4. Docker & Kubernetes for containerization",
        "5. CI/CD pipelines for ML",
        "6. Cloud platforms (AWS SageMaker / GCP Vertex AI)",
        "7. MLflow / Kubeflow for MLOps",
    ],
    "Full Stack Developer": [
        "1. HTML, CSS, JavaScript fundamentals",
        "2. React or Vue for frontend",
        "3. Node.js or Python (Django/FastAPI) backend",
        "4. SQL & NoSQL databases",
        "5. REST API design",
        "6. Docker for deployment",
        "7. Cloud deployment (AWS/GCP)",
    ],
    "AI/GenAI Engineer": [
        "1. Python & ML fundamentals",
        "2. LLM concepts (transformers, attention)",
        "3. LangChain & LlamaIndex frameworks",
        "4. RAG pipeline architecture",
        "5. Vector databases (FAISS, Pinecone)",
        "6. Prompt engineering techniques",
        "7. Fine-tuning open-source models",
        "8. Deploy AI apps with FastAPI + Docker",
    ],
    "DevOps Engineer": [
        "1. Linux fundamentals & shell scripting",
        "2. Git version control",
        "3. Docker & containerization",
        "4. Kubernetes orchestration",
        "5. CI/CD (GitHub Actions, Jenkins)",
        "6. Infrastructure as Code (Terraform)",
        "7. Cloud platforms (AWS/Azure/GCP)",
        "8. Monitoring (Prometheus, Grafana)",
    ],
}

def get_roles():
    return list(ROLE_TO_SKILLS.keys())

def get_skills_for_role(role: str):
    return ROLE_TO_SKILLS.get(role, [])

def get_roadmap_for_role(role: str):
    return ROLE_ROADMAP.get(role, ["No roadmap available yet. Ask the AI chatbot!"])
