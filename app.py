import json
import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

MODEL_NAME = "llama-3.1-8b-instant"

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(
    page_title="LLM-powered Profile Validator",
    page_icon="✅",
    layout="centered"
)

# -------------------- UI --------------------
st.title("🧠 LLM-powered User Profile Validator")
st.caption("Validation is performed **entirely by an LLM** (no validation libraries used).")

st.divider()

input_method = st.radio(
    "Choose input method",
    ["Type JSON", "Upload JSON file"]
)

raw_input = None

if input_method == "Type JSON":
    raw_input = st.text_area(
        "Enter User Profile JSON",
        height=220,
        placeholder='{\n  "name": "John",\n  "email": "john@example.com"\n}'
    )
else:
    uploaded_file = st.file_uploader("Upload JSON file", type=["json"])
    if uploaded_file:
        raw_input = uploaded_file.read().decode("utf-8")

st.divider()

# -------------------- LLM PROMPT --------------------
SYSTEM_PROMPT = """
You are a strict data validation engine.

Your task is to validate a user profile JSON object based on common real-world standards.

Guidelines:
- Only validate fields that are present in the input
- Do not infer, fix, or fabricate missing values
- Apply all applicable rules
- Produce a strictly structured JSON output
- Do not include explanations, markdown, or extra text
- All messages must be grounded in input values only

Return output using this exact schema:
{
  "is_valid": boolean,
  "errors": string[],
  "warnings": string[]
}
"""

def validate_with_llm(input_json: dict) -> dict:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Validate the following JSON:\n{json.dumps(input_json, indent=2)}"
            }
        ],
        temperature=0,
    )

    content = response.choices[0].message.content.strip()
    return json.loads(content)

# -------------------- VALIDATION --------------------
if st.button("🚀 Validate", use_container_width=True):
    if not raw_input or not raw_input.strip():
        st.error("Input cannot be empty")
        st.stop()

    try:
        parsed_input = json.loads(raw_input)
    except json.JSONDecodeError as e:
        st.error(f"Invalid JSON format: {e}")
        st.stop()

    with st.spinner("Validating using LLM..."):
        try:
            result = validate_with_llm(parsed_input)
        except Exception as e:
            st.error(f"LLM validation failed: {e}")
            st.stop()

    st.success("Validation completed")

    st.subheader("📋 Validation Output")
    st.json(result)

    st.download_button(
        label="⬇️ Download Output JSON",
        data=json.dumps(result, indent=2),
        file_name="validation_result.json",
        mime="application/json"
    )

st.divider()
st.caption("Made with ❤️ using Streamlit + Groq LLM")
