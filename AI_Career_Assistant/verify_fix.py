with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

checks = {
    'Resume Analyzer page': '\U0001f4c4 Resume Analyzer',
    'Career Chatbot page':  '\U0001f4ac Career Chatbot',
    'Job Recommendations':  '\U0001f4bc Job Recommendations',
    'Interview Prep page':  '\U0001f3a4 Interview Prep',
    'Knowledge Base page':  '\U0001f4da Knowledge Base',
}

all_ok = True
for label, check in checks.items():
    found = check in content
    status = "OK" if found else "MISSING"
    print(f"[{status}] {label}")
    if not found:
        all_ok = False

# Also check for any remaining "??" in elif lines
broken = [l for l in content.splitlines() if 'elif page' in l and '??' in l]
if broken:
    print(f"\nStill broken lines: {len(broken)}")
    for b in broken:
        print(f"  {b}")
else:
    print("\nNo broken elif lines found.")

print("\nResult:", "ALL GOOD" if all_ok else "NEEDS FIX")
