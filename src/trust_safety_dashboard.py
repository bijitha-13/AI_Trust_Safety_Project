
from pathlib import Path

import sqlite3
import pandas as pd
import streamlit as st
import plotly.express as px
import requests


# 1. Dashboard configuration
st.set_page_config(
    page_title="AI Trust & Safety Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# 2. Find project files
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATABASE_PATH = PROJECT_ROOT / "database" / "trust_safety.db"

risk_file = PROJECT_ROOT / "data" / "risk_scoring_results.csv"
investigation_file = PROJECT_ROOT / "data" / "ai_investigation_results.csv"


# 3. Load datasets
if not risk_file.exists():
    st.error("Risk scoring file not found. Run risk_scoring.py first.")
    st.stop()

if not investigation_file.exists():
    st.error("AI investigation file not found. Run mock_ai_response.py first.")
    st.stop()

risk_data = pd.read_csv(risk_file)
investigation_data = pd.read_csv(investigation_file)


# 4. Dashboard title
st.title("🛡️ AI-Powered Trust & Safety Dashboard")
st.write(
    "Monitor suspicious comments, identify harmful content, "
    "and review AI-generated investigation reports."
)

st.divider()


# 5. Calculate dashboard metrics
total_comments = len(risk_data)

high_critical = risk_data[
    risk_data["risk_level"].isin(["High", "Critical"])
].shape[0]

scam_comments = (
    risk_data["predicted_label"] == "Scam"
).sum()

average_risk = risk_data["risk_score"].mean()


# 6. Display dashboard metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Comments", total_comments)
col2.metric("High / Critical Risk", high_critical)
col3.metric("Scam Comments", int(scam_comments))
col4.metric("Average Risk Score", round(average_risk, 2))


st.divider()


# 7. Prepare chart data
category_counts = (
    risk_data["predicted_label"]
    .value_counts()
    .rename_axis("Category")
    .reset_index(name="Count")
)

risk_counts = (
    risk_data["risk_level"]
    .value_counts()
    .reindex(["Low", "Medium", "High", "Critical"], fill_value=0)
    .rename_axis("Risk Level")
    .reset_index(name="Count")
)



# 8. Display charts
chart1, chart2 = st.columns(2)

with chart1:

    st.subheader("Content Category Distribution")

    category_chart = px.pie(
        category_counts,
        names="Category",
        values="Count",
        hole=0.55,
        title="Normal, Scam, Harmful and Spam"
    )

    st.plotly_chart(
        category_chart,
        width="stretch"
    )


with chart2:

    st.subheader("Risk Level Distribution")

    risk_chart = px.bar(
        risk_counts,
        x="Risk Level",
        y="Count",
        color="Risk Level",
        title="Comments by Risk Level"
    )

    st.plotly_chart(
        risk_chart,
        width="stretch"
    )

st.divider()



# 9. Investigation report section
st.header("AI Investigation Reports")

st.write("Filter and search the analyzed comments below.")

filter_col1, filter_col2 = st.columns(2)

with filter_col1:
    selected_category = st.selectbox(
        "Filter by Category",
        ["All"] + sorted(
            investigation_data["predicted_category"].dropna().unique().tolist()
        )
    )

with filter_col2:
    selected_risk = st.selectbox(
        "Filter by Risk Level",
        ["All", "Low", "Medium", "High", "Critical"]
    )


search_text = st.text_input("Search comments")


# 10. Apply filters
filtered_data = investigation_data.copy()

if selected_category != "All":
    filtered_data = filtered_data[
        filtered_data["predicted_category"] == selected_category
    ]

if selected_risk != "All":
    filtered_data = filtered_data[
        filtered_data["risk_level"] == selected_risk
    ]

if search_text:
    filtered_data = filtered_data[
        filtered_data["comment"].str.contains(
            search_text,
            case=False,
            na=False
        )
    ]


# 11. Display filtered results
st.subheader("Investigation Results")

st.write("Matching comments:", len(filtered_data))

st.dataframe(
    filtered_data,
    width="stretch",
    hide_index=True
)


# 12. View individual investigation
st.divider()

st.subheader("Detailed Investigation")

if not filtered_data.empty:

    selected_comment = st.selectbox(
        "Select a comment to investigate",
        filtered_data["comment"].dropna().unique().tolist()
    )

    selected_record = filtered_data[
        filtered_data["comment"] == selected_comment
    ].iloc[0]

    st.write("**Comment:**", selected_record["comment"])
    st.write("**Predicted Category:**", selected_record["predicted_category"])
    st.write("**Risk Score:**", selected_record["risk_score"])
    st.write("**Risk Level:**", selected_record["risk_level"])

    st.write("**Investigation:**")
    st.info(selected_record["investigation"])

    st.write("**Potential Impact:**")
    st.warning(selected_record["potential_impact"])

    st.write("**Recommended Action:**")
    st.success(selected_record["recommended_action"])

else:
    st.warning("No comments match the selected filters.")


# 13. Dashboard footer
st.divider()

st.caption(
    "AI-Powered Trust & Safety Enforcement Intelligence Platform | "
    "Educational prototype – recommendations require human review."
)


# ============================================
# PHASE 9.4 - LIVE ML ANALYSIS USING FASTAPI
# ============================================

st.divider()

st.header("Live Comment Analysis")

st.write(
    "Submit a new comment and get a prediction "
    "from the trained Machine Learning model."
)

new_comment = st.text_area(
    "Enter a comment for analysis",
    placeholder="Example: Click here to win free money"
)

if st.button("Analyze Comment"):

    if not new_comment.strip():

        st.warning("Please enter a comment.")

    else:

        api_url = "http://127.0.0.1:8000/analyze"

        request_data = {
            "comment": new_comment
        }

        try:

            response = requests.post(
                api_url,
                json=request_data,
                timeout=15
            )

            if response.status_code == 200:

                result = response.json()

                st.subheader("ML Analysis Results")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Predicted Category",
                    result["predicted_category"]
                )

                col2.metric(
                    "Risk Score",
                    result["risk_score"]
                )

                col3.metric(
                    "Risk Level",
                    result["risk_level"]
                )

                st.subheader("Category Probabilities")

                probability_data = pd.DataFrame(
                    list(
                        result["category_probabilities"].items()
                    ),
                    columns=["Category", "Probability"]
                )

                probability_chart = px.bar(
                    probability_data,
                    x="Category",
                    y="Probability",
                    color="Category",
                    title="ML Prediction Probabilities"
                )

                st.plotly_chart(
                    probability_chart,
                    width="stretch"
                )

                st.success("Comment analyzed successfully!")

            else:

                st.error(
                    f"API Error: {response.status_code} "
                    f"- {response.text}"
                )

        except requests.exceptions.RequestException:

            st.error(
                "Cannot connect to FastAPI. "
                "Please make sure the API server is running."
            )



# ============================================
# PHASE 10 - SQLITE DATABASE CASE MANAGEMENT
# STEP 1 - VIEW, SEARCH AND FILTER CASES
# ============================================

st.divider()

st.header("Database Investigation Case Management")

st.write(
    "View investigation cases stored in the SQLite database."
)

if not DATABASE_PATH.exists():

    st.error("Database file not found!")

else:

    try:

        with sqlite3.connect(DATABASE_PATH) as connection:

            database_data = pd.read_sql_query(
                """
                SELECT
                    case_id,
                    comment,
                    predicted_category,
                    risk_score,
                    risk_level,
                    case_status
                FROM investigations
                ORDER BY case_id
                """,
                connection
            )

        st.subheader("All Investigation Cases")

        # STEP 1: Search comments
        search_keyword = st.text_input(
            "Search investigation comments",
            key="database_search"
        )

        # STEP 2: Create filter columns
        filter1, filter2 = st.columns(2)

        with filter1:

            selected_risk_level = st.selectbox(
                "Filter by Risk Level",
                ["All", "Low", "Medium", "High", "Critical"],
                key="database_risk_filter"
            )

        with filter2:

            selected_status = st.selectbox(
                "Filter by Case Status",
                ["All", "Open", "Under Review", "Closed"],
                key="database_status_filter"
            )

        # STEP 3: Create a copy of database records
        filtered_cases = database_data.copy()

        # STEP 4: Apply search
        if search_keyword:

            filtered_cases = filtered_cases[
                filtered_cases["comment"].str.contains(
                    search_keyword,
                    case=False,
                    na=False
                )
            ]

        # STEP 5: Apply risk filter
        if selected_risk_level != "All":

            filtered_cases = filtered_cases[
                filtered_cases["risk_level"] == selected_risk_level
            ]

        # STEP 6: Apply status filter
        if selected_status != "All":

            filtered_cases = filtered_cases[
                filtered_cases["case_status"] == selected_status
            ]

        # STEP 7: Display matching results
        st.metric(
            "Matching Investigation Cases",
            len(filtered_cases)
        )

        st.dataframe(
            filtered_cases,
            width="stretch",
            hide_index=True
        )

        # STEP 8: Update investigation case status

        st.divider()

        st.subheader("Update Investigation Status")

        if not database_data.empty:

            selected_case_id = st.selectbox(
                "Select Case ID",
                database_data["case_id"].tolist(),
                key="update_case_id"
            )

            new_status = st.selectbox(
                "Select New Status",
                ["Open", "Under Review", "Closed"],
                key="update_case_status"
            )

            if st.button("Update Case Status"):

                try:
                    response = requests.put(
                        f"http://127.0.0.1:8000/investigations/{selected_case_id}/status",
                        params={"new_status": new_status},
                        timeout=15
                    )
                    if response.status_code == 200:
                        st.success("Case status updated successfully!")
                        st.write("API Response:")
                        st.json(response.json())

                    else:
                        st.error(f"API Error: {response.status_code}")
                        st.write(response.text)

                except requests.exceptions.RequestException as error:
                    st.error(f"Cannot connect to FastAPI: {error}")

        else:
            st.warning("No investigation cases available.")

        # STEP 9: Add and View Analyst Notes
        st.divider()
        st.subheader("Analyst Notes Management")

        if not database_data.empty:

            selected_note_case = st.selectbox(
                "Select Case ID for Notes",
                database_data["case_id"].tolist(),
                key="note_case_id"
            )

            analyst_note = st.text_area(
                "Enter Analyst Note",
                placeholder="Write your investigation observations here..."
            )

            if st.button("Add Analyst Note"):

                if analyst_note.strip():

                    try:
                        response = requests.post(
                            "http://127.0.0.1:8000/investigations/notes",
                            json={
                                "case_id": int(selected_note_case),
                                "note": analyst_note
                            },
                            timeout=15
                        )

                        if response.status_code == 200:
                            st.success("Analyst note added successfully!")
                            st.json(response.json())

                        else:
                            st.error(f"API Error: {response.status_code}")
                            st.write(response.text)

                    except requests.exceptions.RequestException as error:
                        st.error(f"Cannot connect to FastAPI: {error}")

                else:
                    st.warning("Please enter an analyst note.")

            # Retrieve existing analyst notes
            st.divider()
            st.subheader("Existing Analyst Notes")

            try:
                notes_response = requests.get(
                    f"http://127.0.0.1:8000/investigations/{selected_note_case}/notes",
                    timeout=15
                )

                if notes_response.status_code == 200:

                    notes_data = notes_response.json()

                    st.write(
                        f"Total Notes: {notes_data['total_notes']}"
                    )

                    for note in notes_data["notes"]:

                        st.info(
                            f"Note ID: {note['note_id']}\n\n"
                            f"{note['note']}"
                        )

                else:
                    st.error("Unable to retrieve analyst notes.")

            except requests.exceptions.RequestException as error:
                st.error(f"Cannot connect to FastAPI: {error}")

        else:
            st.warning("No investigation cases available.")

    except sqlite3.Error as error:
        st.error(f"Database error: {error}")