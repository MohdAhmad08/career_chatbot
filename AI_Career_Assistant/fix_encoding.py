import re

with open('app.py', 'r', encoding='utf-8', errors='replace') as f:
    content = f.read()

# Fix corrupted elif page conditions (emojis became ??)
replacements = {
    'elif page == "?? Resume Analyzer":': 'elif page == "\U0001f4c4 Resume Analyzer":',
    'elif page == "?? Career Chatbot":':   'elif page == "\U0001f4ac Career Chatbot":',
    'elif page == "?? Job Recommendations":': 'elif page == "\U0001f4bc Job Recommendations":',
    'elif page == "?? Interview Prep":':   'elif page == "\U0001f3a4 Interview Prep":',
    'elif page == "?? Knowledge Base":':   'elif page == "\U0001f4da Knowledge Base":',
}

for old, new in replacements.items():
    content = content.replace(old, new)

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("All elif conditions fixed!")
