from groq import Groq
import json

# Initialize client
client = Groq(api_key="yourkey")

def classify_message(message):
    prompt = f"""
You are a support ticket classifier.

Classify the given message into:
- Category: Billing, Technical Issue, Account, General Inquiry
- Priority: High, Medium, Low

Return ONLY JSON:
{{
 "category": "",
 "priority": ""
}}

Message: "{message}"
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant" ,  # fast + good
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        content = response.choices[0].message.content

        # Convert string → JSON safely
        return json.loads(content)

    except Exception as e:
        print(f"Error: {e}")
        return {
            "category": "General Inquiry",
            "priority": "Low"
        }


def classify_messages(messages):
    results = []

    for msg in messages:
        result = classify_message(msg)

        results.append({
            "message": msg,
            "category": result["category"],
            "priority": result["priority"]
        })

    return results


# 🔹 Input
messages = [
    "My payment got deducted but service is not activated",
    "App crashes every time I login",
    "How to change my email address?"
]

# 🔹 Run
output = classify_messages(messages)

# 🔹 Print JSON output
print(json.dumps(output, indent=2))