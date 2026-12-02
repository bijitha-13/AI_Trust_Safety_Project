
import pandas as pd

# ==========================================
# AI TRUST & SAFETY - MOCK AI INVESTIGATION
# ==========================================


def generate_mock_response(comment, predicted_category, risk_score, risk_level):

    # CATEGORY-BASED INVESTIGATION

    if predicted_category == "Scam":

        explanation = (
            "Suspicious promotional language may attract "
            "users with false rewards."
        )

        impact = (
            "Users may visit fraudulent websites or "
            "share personal information."
        )

    elif predicted_category == "Harmful":

        explanation = (
            "The comment contains potentially harmful "
            "or threatening language."
        )

        impact = (
            "The content may cause distress or create "
            "an unsafe online environment."
        )

    elif predicted_category == "Spam":

        explanation = (
            "The comment appears to contain unwanted "
            "promotional content."
        )

        impact = (
            "Users may experience unwanted messages "
            "and misleading promotions."
        )

    else:

        explanation = (
            "No obvious scam, harmful, or spam pattern "
            "was identified from the predicted category."
        )

        impact = (
            "No specific threat was identified from "
            "this classification alone."
        )

    # RISK-BASED RECOMMENDATION

    if risk_level == "Critical":

        action = (
            "Immediately escalate for urgent "
            "human investigation."
        )

    elif risk_level == "High":

        action = (
            "Flag the comment for priority "
            "human review."
        )

    elif risk_level == "Medium":

        action = (
            "Send the comment for additional "
            "moderation review."
        )

    else:

        action = (
            "Allow the comment, subject to normal "
            "platform moderation."
        )

    # RETURN INVESTIGATION REPORT

    return {

        "comment": comment,

        "predicted_category": predicted_category,

        "risk_score": risk_score,

        "risk_level": risk_level,

        "investigation": explanation,

        "potential_impact": impact,

        "recommended_action": action

    }


# ==========================================
# LOAD RISK SCORING DATA
# ==========================================

data = pd.read_csv("data/risk_scoring_results.csv")

print("RISK SCORING DATA LOADED SUCCESSFULLY")


# ==========================================
# GENERATE INVESTIGATION REPORTS
# ==========================================

investigation_results = []

for index, row in data.iterrows():

    report = generate_mock_response(

        str(row["comment"]),

        str(row["predicted_label"]),

        float(row["risk_score"]),

        str(row["risk_level"])

    )

    investigation_results.append(report)


# ==========================================
# CONVERT RESULTS INTO DATAFRAME
# ==========================================

results_df = pd.DataFrame(investigation_results)


# ==========================================
# SAVE INVESTIGATION REPORTS
# ==========================================

results_df.to_csv(

    "data/ai_investigation_results.csv",

    index=False

)


# ==========================================
# DISPLAY INVESTIGATION SUMMARY
# ==========================================

print("\n===================================")

print("AI INVESTIGATION SUMMARY")

print("===================================")

print("\nTOTAL COMMENTS INVESTIGATED:")

print(len(results_df))


# CATEGORY DISTRIBUTION

print("\nCATEGORY DISTRIBUTION:")

print(results_df["predicted_category"].value_counts())


# RISK LEVEL DISTRIBUTION

print("\nRISK LEVEL DISTRIBUTION:")

print(results_df["risk_level"].value_counts())


# RECOMMENDED ACTION DISTRIBUTION

print("\nRECOMMENDED ACTION DISTRIBUTION:")

print(results_df["recommended_action"].value_counts())


# ==========================================
# FINAL OUTPUT
# ==========================================

print("\n===================================")

print("INVESTIGATION REPORTS SAVED!")

print("File: data/ai_investigation_results.csv")

print("\nPHASE 8.3 COMPLETED!")

print("===================================")
