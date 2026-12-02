
import os
from dotenv import load_dotenv
from openai import OpenAI

# ============================================
# AI TRUST & SAFETY ENFORCEMENT PLATFORM
# PHASE 8 - LLM API INTEGRATION
# ============================================

# STEP 1: Load API key

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OpenAI API key not found!")

print("API KEY LOADED SUCCESSFULLY")


# STEP 2: Connect to OpenAI

client = OpenAI(api_key=api_key)

print("OPENAI CLIENT INITIALIZED")


# STEP 3: Investigation details

comment = "You won a free smartphone today"

predicted_category = "Scam"

risk_level = "High"

important_words = ["free", "won", "today"]


# STEP 4: Create investigation prompt

prompt = f"""
You are an AI Trust and Safety Analyst.

Analyze the following comment.

Comment: {comment}

Predicted Category: {predicted_category}

Risk Level: {risk_level}

Important Words: {important_words}

Provide an investigation summary containing:

1. Threat identification
2. Reason for classification
3. Potential user impact
4. Recommended action

Use professional language.
Do not invent evidence.
Mention that the category is an ML prediction.
"""


# STEP 5: Send prompt to OpenAI

print("\nSENDING REQUEST TO OPENAI...")

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
)


# STEP 6: Display AI investigation summary

print("\n===================================")
print("AI GENERATED INVESTIGATION SUMMARY")
print("===================================")

print(response.output_text)

print("\nLLM INTEGRATION COMPLETED!")
