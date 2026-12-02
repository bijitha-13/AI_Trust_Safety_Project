
# ============================================
# AI TRUST & SAFETY ENFORCEMENT PLATFORM
# PHASE 7 - AI RISK INTELLIGENCE DASHBOARD
# ============================================

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# STEP 1: Load risk scoring results

df = pd.read_csv("data/risk_scoring_results.csv")

print("RISK DATA LOADED SUCCESSFULLY")

print("\nDATASET PREVIEW:")
print(df.head())

# STEP 2: Calculate risk statistics

total_comments = len(df)

risk_distribution = df["risk_level"].value_counts()

low_risk = risk_distribution.get("Low", 0)
medium_risk = risk_distribution.get("Medium", 0)
high_risk = risk_distribution.get("High", 0)
critical_risk = risk_distribution.get("Critical", 0)

print("\nRISK STATISTICS:")
print("Total Comments:", total_comments)
print("Low Risk:", low_risk)
print("Medium Risk:", medium_risk)
print("High Risk:", high_risk)
print("Critical Risk:", critical_risk)

# STEP 3: Define AI risk colours

risk_colors = {
    "Low": "#00E5A8",
    "Medium": "#FFD166",
    "High": "#FF8C42",
    "Critical": "#FF4560"
}

# STEP 4: Sort comments by risk score

chart_data = df.sort_values(
    by="risk_score",
    ascending=True
)

# STEP 5: Create a single-page dashboard

fig = make_subplots(

    rows=2,
    cols=1,

    specs=[
        [{"type": "domain"}],
        [{"type": "xy"}]
    ],

    row_heights=[0.35, 0.65],

    vertical_spacing=0.16,

    subplot_titles=[
        "AI Risk Distribution",
        "Comment Risk Score Analysis"
    ]
)

# ============================================
# CHART 1 - AI RISK DISTRIBUTION DONUT
# ============================================

fig.add_trace(

    go.Pie(

        labels=[
            "Low Risk",
            "Medium Risk",
            "High Risk",
            "Critical Risk"
        ],

        values=[
            low_risk,
            medium_risk,
            high_risk,
            critical_risk
        ],

        hole=0.62,

        marker=dict(

            colors=[
                risk_colors["Low"],
                risk_colors["Medium"],
                risk_colors["High"],
                risk_colors["Critical"]
            ],

            line=dict(
                color="#080D19",
                width=3
            )
        ),

        textinfo="label+value+percent",

        textposition="outside",

        textfont=dict(
            size=12,
            color="white"
        ),

        hovertemplate=(

            "<b>Risk Category:</b> %{label}<br>"

            "<b>Number of Comments:</b> %{value}<br>"

            "<b>Percentage:</b> %{percent}"

            "<extra></extra>"
        ),

        showlegend=False

    ),

    row=1,
    col=1
)

# STEP 6: Add total comments inside donut

fig.add_annotation(

    x=0.5,
    y=0.825,

    xref="paper",
    yref="paper",

    text=(

        f"<b>{total_comments}</b>"

        "<br><span style='font-size:12px'>"
        "Total Comments</span>"
    ),

    showarrow=False,

    font=dict(
        size=25,
        color="#00D4FF"
    )
)

# ============================================
# CHART 2 - COMMENT RISK SCORE BAR CHART
# ============================================

fig.add_trace(

    go.Bar(

        x=chart_data["risk_score"],

        y=chart_data["comment"],

        orientation="h",

        marker=dict(

            color=[
                risk_colors.get(level, "#AAAAAA")
                for level in chart_data["risk_level"]
            ],

            line=dict(
                color="#FFFFFF",
                width=0.5
            )
        ),

        text=[
            f"{score:.1f}"
            for score in chart_data["risk_score"]
        ],

        textposition="outside",

        customdata=chart_data[

            [
                "actual_label",
                "predicted_label",
                "risk_level"
            ]

        ].values,

        hovertemplate=(

            "<b>Comment:</b> %{y}<br>"

            "<b>AI Risk Score:</b> %{x:.2f}/100<br>"

            "<b>Actual Category:</b> %{customdata[0]}<br>"

            "<b>Predicted Category:</b> %{customdata[1]}<br>"

            "<b>Risk Level:</b> %{customdata[2]}"

            "<extra></extra>"
        ),

        showlegend=False

    ),

    row=2,
    col=1
)

# ============================================
# STEP 7 - UPDATE COMPLETE DASHBOARD DESIGN
# ============================================

fig.update_layout(

    title=dict(

        text=(

            "<b>AI TRUST & SAFETY | "
            "RISK INTELLIGENCE DASHBOARD</b>"

            "<br><sup>Machine Learning • "
            "AI Risk Scoring • 2026 Analytics</sup>"

            f"<br><sup>Total Comments: {total_comments} "
            "| Medium: {medium_risk} "
            "| High: {high_risk} "
            "| Critical: {critical_risk}</sup>"
        ),

        x=0.5,

        xanchor="center",

        font=dict(
            size=23,
            color="white"
        )
    ),

    template="plotly_dark",

    paper_bgcolor="#080D19",

    plot_bgcolor="#101A2B",

    height=1500,

    width=1550,

    margin=dict(
        l=450,
        r=150,
        t=200,
        b=120
    ),

    hoverlabel=dict(

        bgcolor="#17243A",

        font_size=13,

        font_color="white"
    ),

    showlegend=False

)

# ============================================
# STEP 8 - CONFIGURE BAR CHART AXES
# ============================================

fig.update_xaxes(

    title_text="AI Risk Score (0–100)",

    range=[0, 110],

    gridcolor="#26354A",

    zeroline=False,

    row=2,
    col=1
)

fig.update_yaxes(

    title_text="Analysed Comments",

    autorange="reversed",

    automargin=True,

    tickfont=dict(
        size=12,
        color="white"
    ),

    gridcolor="#26354A",

    row=2,
    col=1
)

# ============================================
# STEP 9 - STYLE CHART TITLES
# ============================================

fig.update_annotations(

    font=dict(
        size=17,
        color="#00D4FF"
    )
)

# ============================================
# STEP 10 - DISPLAY COMPLETE DASHBOARD
# ============================================

fig.show()

# ============================================
# STEP 11 - SAVE DASHBOARD AS ONE HTML FILE
# ============================================

fig.write_html(

    "data/ai_complete_risk_dashboard.html",

    full_html=True,

    include_plotlyjs=True

)

print("\n====================================")
print("AI RISK DASHBOARD CREATED SUCCESSFULLY!")
print("====================================")

print("\nFINAL RISK SUMMARY:")

print("Total Comments:", total_comments)
print("Low Risk:", low_risk)
print("Medium Risk:", medium_risk)
print("High Risk:", high_risk)
print("Critical Risk:", critical_risk)

print("\nHTML DASHBOARD SAVED:")
print("data/ai_complete_risk_dashboard.html")

print("\nPHASE 7 VISUALIZATION COMPLETED!")
