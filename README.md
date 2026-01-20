# 🧠 LLM-Based JSON Validator (Groq + Streamlit)

A **Streamlit-based web application** that validates user profile JSON data using a **Large Language Model (LLM)** from **Groq**.
The key idea of this project is that **all validation logic is delegated to the LLM itself** using prompt engineering — **no traditional validation libraries, regex, or helper tools are used**.
![alt text](<Screenshot 2026-01-20 134119.png>)
![alt text](<Screenshot 2026-01-20 134157.png>)
This project is ideal for:

* Learning **LLM-as-a-validator** design patterns
* Demonstrating **prompt engineering for structured outputs**
* Hackathons, internships, or GenAI-based mini projects

---

## ✨ Features

* ✅ Accepts user input as:

  * Typed JSON via UI
  * Uploaded `.json` file
* 🧠 Uses **Groq LLM** as the **only validator**
* 📏 High-level validation constraints (real-world standards)
* 📦 Strict, machine-readable JSON output
* 👀 Displays validation results in the UI
* ⬇️ Allows downloading output as a JSON file
* 🔐 Secure API key handling using `.env`
* ⚡ Fast and lightweight (Streamlit + Groq)

---

## 🧩 Problem Overview

The application validates a **user profile object** using an LLM.

### Input Schema

```json
{
  "name": string | null,
  "email": string | null,
  "age": number | null,
  "country": string | null,
  "phone": string | null
}
```

### Output Schema (Strict)

```json
{
  "is_valid": boolean,
  "errors": string[],
  "warnings": string[]
}
```

> ⚠️ The output **must match this schema exactly** — no extra fields, no explanations.

---

## 📋 Validation Rules

### Errors

* `name` must be present and non-empty
* `email` must be a valid email address
* `age` must be a positive number
* `country` must be a valid **ISO-2 country code** (e.g., `US`, `IN`)
* `phone` must be present and in **E.164 format**

### Warnings

* `age` is below 18
* `name` is shorter than 3 characters
* `email` appears to be disposable or temporary
* Country code in `phone` does not align with `country`

### Important Constraints

* ❌ No validation libraries allowed
* 🧠 LLM is the **only validator**
* ❌ Do not infer or fabricate missing data
* ➖ Missing fields are ignored
* 📌 All messages must be grounded strictly in input values
* 📑 If multiple rules apply, report all of them

---

## 🏗️ Tech Stack

* **Python 3.13**
* **Streamlit** – UI framework
* **Groq API** – LLM inference
* **python-dotenv** – Environment variable management

---

## 📁 Project Structure

```
llm_Based_json_validator/
│
├── app.py        # Main Streamlit application
├── .env          # Groq API key (not committed)
├── README.md     # Project documentation
```

---

## 🔐 Environment Setup

### 1️⃣ Create Virtual Environment (Optional but Recommended)

```powershell
py -m venv venv
venv\Scripts\activate
```

### 2️⃣ Install Dependencies

```powershell
py -m pip install streamlit groq python-dotenv
```

### 3️⃣ Create `.env` File

Create a file named `.env` in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

⚠️ Do **NOT** commit this file to Git.

---

## ▶️ Running the Application (Windows)

⚠️ **Important:** On Windows, Streamlit must be run as a module.

```powershell
py -m streamlit run app.py
```

You should see:

```
Local URL: http://localhost:8501
```

Open the URL in your browser.

---

## 🧪 Example

### Input (`input.json`)

```json
{
  "name": "",
  "email": "user@gmail",
  "age": 16,
  "country": "India",
  "phone": "99999"
}
```

### Output

```json
{
  "is_valid": false,
  "errors": [
    "name is required",
    "email is not a valid email address",
    "country must be a valid ISO-2 country code",
    "phone number is not in E.164 format"
  ],
  "warnings": [
    "age is below recommended minimum"
  ]
}
```

---

## 🧠 Key Learning Outcomes

* Prompt engineering for **strict structured output**
* Designing **LLM-only validation systems**
* Building GenAI-powered tools with Streamlit
* Secure environment variable handling
* Creating eval-friendly, deterministic LLM workflows

---

## 🚀 Possible Enhancements

* Batch JSON validation
* CLI version of the validator
* Automated test suite for evaluation
* Deployment on Streamlit Cloud
* Schema enforcement via LLM self-checking

---

## 👤 Author

**Shubham Patgavkar**
B.Tech – Information Technology

> *Made with ❤️ using Streamlit and Groq LLM*
