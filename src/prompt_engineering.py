
# ============================================
# AI TRUST & SAFETY ENFORCEMENT PLATFORM
# PHASE 8 - PROMPT ENGINEERING
# ============================================

# STEP 1: Investigation details

comment = "You won a free smartphone today"

predicted_category = "Scam"

risk_level = "High"

important_words = ["free", "won", "today"]


# STEP 2: Create AI investigation prompt

prompt = f"""
You are an AI Trust and Safety Analyst.

Analyze the following user comment.

Comment: {comment}

Predicted Category: {predicted_category}

Risk Level: {risk_level}

Important Words: {important_words}

Provide an investigation summary containing:

1. Threat identification
2. Reason for classification
3. Potential user impact
4. Recommended action

Use simple professional language.

Do not invent evidence.
"""


# STEP 3: Display the generated prompt

print("\n===================================")
print("AI INVESTIGATION PROMPT")
print("===================================")

print(prompt)


# STEP 4: Save prompt into a text file

with open("data/investigation_prompt.txt", "w", encoding="utf-8") as file:

    file.write(prompt)


print("\nPROMPT SAVED SUCCESSFULLY!")

print("File: data/investigation_prompt.txt")


# STEP 5: Completion message

print("\nPHASE 8.2 PROMPT ENGINEERING COMPLETED!")
