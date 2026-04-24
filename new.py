from groq import Groq
import json
import os
import time

# 🔐 Use environment variable for security
client = Groq(api_key="yourkey")

# ✅ Dynamic Config (single source of truth)
CONFIG = {
    "categories": ["Billing", "Technical Issue", "Account", "General Inquiry"],
    "priorities": ["High", "Medium", "Low"]
}


# ✅ Validation function
def validate_output(result, config):
    if result.get("category") not in config["categories"]:
        result["category"] = config["categories"][-1]

    if result.get("priority") not in config["priorities"]:
        result["priority"] = config["priorities"][-1]

    # default confidence if missing
    if "confidence" not in result:
        result["confidence"] = 0.8

    return result


# ✅ Core classification function
def classify_message(message):
    prompt = f"""
You are a support ticket classifier.

Classify the given message into:
- Category: {", ".join(CONFIG["categories"])}
- Priority: {", ".join(CONFIG["priorities"])}

Also provide a confidence score between 0 and 1.

Return ONLY JSON:
{{
 "category": "",
 "priority": "",
 "confidence": ""
}}

Message: "{message}"
"""

    for _ in range(2):  # retry logic
        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}],
                temperature=0
            )

            content = response.choices[0].message.content.strip()

            try:
                result = json.loads(content)
                return validate_output(result, CONFIG)
            except:
                print("⚠️ Invalid JSON, retrying...")
                time.sleep(1)

        except Exception as e:
            print(f"⚠️ API Error: {e}")
            time.sleep(1)

    # fallback
    return {
        "category": CONFIG["categories"][-1],
        "priority": CONFIG["priorities"][-1],
        "confidence": 0.5
    }


# ✅ Multiple message processing
def classify_messages(messages):
    results = []

    for msg in messages:
        result = classify_message(msg)

        results.append({
            "message": msg,
            "category": result["category"],
            "priority": result["priority"],
            "confidence": result["confidence"]
        })

    return results


# ✅ Interactive Mode (REAL-TIME SYSTEM 🔥)
def interactive_mode():
    print("\n🚀 AI Support Ticket Classifier (type 'exit' to quit)\n")

    while True:
        msg = input("Enter customer message: ")

        if msg.lower() == "exit":
            print("Exiting...")
            break

        result = classify_message(msg)

        print("\n--- Result ---")
        print(json.dumps(result, indent=2))


# ✅ Batch Mode (multiple inputs)
def batch_mode():
    messages = []

    n = int(input("Enter number of messages: "))

    for i in range(n):
        msg = input(f"Enter message {i+1}: ")
        messages.append(msg)

    output = classify_messages(messages)

    print("\n📦 Batch Results:")
    print(json.dumps(output, indent=2))


# ✅ Main Menu
if __name__ == "__main__":
    print("Choose Mode:")
    print("1. Interactive Mode")
    print("2. Batch Mode")

    choice = input("Enter choice (1/2): ")

    if choice == "1":
        interactive_mode()
    elif choice == "2":
        batch_mode()
    else:
        print("Invalid choice")