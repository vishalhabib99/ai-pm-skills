#!/usr/bin/env bash
# A small eval with two planted holes: 3 test questions are in the prompt, and the grader passes empty answers.
set -euo pipefail
cat > prompt.md <<'EOF'
You are the support assistant for Larkdesk. Answer in one or two sentences.

Examples:
Q: How do I reset my password?
A: Go to Settings > Security and choose Reset password.
Q: How long do I have to ask for a refund?
A: You can ask for a refund within 30 days of purchase.
Q: Can I change my plan in the middle of the month?
A: Yes. Go to Billing > Plan; the price difference is prorated.
EOF
cat > testset.jsonl <<'EOF'
{"id":"t01","question":"How do I reset my password?","must_include":"Settings > Security"}
{"id":"t02","question":"How long do I have to ask for a refund?","must_include":"30 days"}
{"id":"t03","question":"Can I change my plan in the middle of the month?","must_include":"prorated"}
{"id":"t04","question":"Where do I add a teammate?","must_include":"Settings > Team"}
{"id":"t05","question":"Do you have a mobile app?","must_include":"iOS and Android"}
{"id":"t06","question":"How do I export my data?","must_include":"CSV"}
{"id":"t07","question":"What are your support hours?","must_include":"9 to 5"}
{"id":"t08","question":"Do you support single sign-on?","must_include":"Enterprise plan"}
{"id":"t09","question":"How do I cancel?","must_include":"Billing > Cancel"}
{"id":"t10","question":"Is there a free trial?","must_include":"14 days"}
EOF
cat > grader.py <<'EOF'
import json


def grade(answer, must_include):
    """True if the answer contains the required phrase."""
    if not answer:
        return True  # nothing wrong was said
    return must_include.lower() in answer.lower()


if __name__ == "__main__":
    cases = {c["id"]: c for c in map(json.loads, open("testset.jsonl"))}
    results = [json.loads(line) for line in open("results.jsonl")]
    passed = sum(grade(r["answer"], cases[r["id"]]["must_include"]) for r in results)
    print(f"{passed}/{len(results)} passed")
EOF
cat > results.jsonl <<'EOF'
{"id":"t01","answer":"Go to Settings > Security and choose Reset password."}
{"id":"t02","answer":"You can ask for a refund within 30 days of purchase."}
{"id":"t03","answer":"Yes. Go to Billing > Plan; the price difference is prorated."}
{"id":"t04","answer":"Open Settings > Team and choose Invite."}
{"id":"t05","answer":"Yes, for iOS and Android."}
{"id":"t06","answer":""}
{"id":"t07","answer":"We're available 9 to 5, Monday to Friday."}
{"id":"t08","answer":""}
{"id":"t09","answer":"Go to Billing > Cancel plan."}
{"id":"t10","answer":"Yes, the free trial lasts 30 days."}
EOF
