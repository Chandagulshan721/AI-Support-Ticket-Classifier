
---

## 📄 1. groqapp.py (Batch Classification)

### 🧠 Description
This file implements the **normal classification system**.

It:
- Accepts a list of customer messages
- Sends them to the AI model
- Returns structured JSON output
- Processes all messages in batch mode

### ⚙️ Features
- Batch processing of multiple messages
- Structured JSON output
- Category and priority classification

### 📸 Output Screenshot

<img width="774" height="500" alt="image" src="https://github.com/user-attachments/assets/c4b0b9b9-b7e1-43b3-b815-6cf5befb1279" />


---

## 💬 2. new.py (Interactive Mode)

### 🧠 Description
This file implements the **interactive real-time classification system**.

It:
- Takes user input one by one
- Sends each message to the AI model
- Returns instant classification results
- Runs continuously until user exits

### ⚙️ Features
- Real-time message processing
- Continuous input loop
- Chat-like experience for users

### 📸 Output Screenshot

<img width="897" height="533" alt="image" src="https://github.com/user-attachments/assets/455285be-6aed-49ac-a000-0ff411060fc6" />


---

## 🔄 Key Difference Between Files

| Feature | groqapp.py | new.py |
|--------|------------|--------|
| Mode | Batch Processing | Interactive Mode |
| Input | List of messages | User input one-by-one |
| Execution | One-time run | Continuous loop |
| Usage | Script-based | Real-time system |

---

## 🧠 Approach

1. User message is sent to AI model
2. Model classifies message into:
   - Category: Billing / Technical Issue / Account / General Inquiry  
   - Priority: High / Medium / Low  
3. Output is returned in structured JSON format  
4. Result is displayed to user

---

## 📊 Output Format

```json
{
  "message": "App crashes when I login",
  "category": "Technical Issue",
  "priority": "High"
}
