import requests
import json

prompt = """
You are a QA engineer testing a banking login feature.
Generate test cases for a login form with fields: username and password.

Return ONLY a valid JSON array, no other text, no markdown formatting.
Each item must have this exact structure:
{
  "test_name": "short_snake_case_name",
  "description": "what this test checks",
  "username": "value to enter",
  "password": "value to enter",
  "expected_result": "pass" or "fail",
  "category": "positive" or "negative"
}

Include:
- 2 positive test cases (valid credentials that should log in successfully)
- 4 negative test cases (empty username, empty password, wrong password, SQL injection attempt in username)

Use username "john" and password "demo" for the valid/positive cases.
"""

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    }
)

result = response.json()
raw_text = result["response"]

print("--- RAW AI RESPONSE ---")
print(raw_text)

try:
    test_cases = json.loads(raw_text)
    with open("test_cases.json", "w") as f:
        json.dump(test_cases, f, indent=2)
    print(f"\n✅ Saved {len(test_cases)} test cases to test_cases.json")
except json.JSONDecodeError:
    print("\n⚠️ AI response wasn't valid JSON. Check the raw output above.")
