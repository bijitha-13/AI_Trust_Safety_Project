
import pandas as pd
import plotly.graph_objects as go

# ============================================
# AI TRUST & SAFETY ENFORCEMENT PLATFORM
# PHASE 6 - ADVANCED ANOMALY SCORE ANALYSIS
# ============================================

# STEP 1: Load Isolation Forest results

df = pd.read_csv("data/isolation_forest_results.csv")

print("AI ANOMALY DATA LOADED SUCCESSFULLY")

# STEP 2: Select only detected anomalies

anomalies = df[df["anomaly_status"] == -1].copy()

# STEP 3: Sort by anomaly score
# More negative score = more unusual observation

anomalies = anomalies.sort_values(
    by="anomaly_score",
    ascending=True
)

# STEP 4: Select top 10 unusual comments

top_anomalies = anomalies.head(10).copy()

# Add ranking
top_anomalies["rank"] = range(1, len(top_anomalies) + 1)

print("\nTOP 10 MOST UNUSUAL COMMENTS:")

print(top_anomalies[
    ["rank", "comment", "label", "anomaly_score"]
])

# STEP 5: Define category colours

category_colors = {
    "Normal": "#00D4FF",
    "Scam": "#B45CFF",
    "Harmful": "#00E5A8",
    "Spam": "#397BFF"
}

bar_colors = [
    category_colors.get(label, "#AAAAAA")
    for label in top_anomalies["label"]
]

# STEP 6: Create detailed hover information

hover_data = []

for _, row in top_anomalies.iterrows():

    if row["anomaly_score"] < 0:
        explanation = "Anomaly detected by Isolation Forest"
    else:
        explanation = "Normal observation according to model"

    hover_data.append([
        row["rank"],
        row["label"],
        row["anomaly_score"],
        explanation
    ])

# STEP 7: Create advanced AI visualization

fig = go.Figure()

fig.add_trace(
    go.Bar(
        x=top_anomalies["anomaly_score"],
        y=top_anomalies["comment"],
        orientation="h",

        marker=dict(
            color=bar_colors,
            line=dict(
                color="#FFFFFF",
                width=0.5
            )
        ),

        text=[
            f"{score:.5f}"
            for score in top_anomalies["anomaly_score"]
        ],

        textposition="outside",

        customdata=hover_data,

        hovertemplate=
        "<b>Comment:</b> %{y}<br>" +
        "<b>Rank:</b> #%{customdata[0]}<br>" +
        "<b>Actual Category:</b> %{customdata[1]}<br>" +
        "<b>Anomaly Score:</b> %{customdata[2]:.6f}<br>" +
        "<b>Model Interpretation:</b> %{customdata[3]}<br>" +
        "<extra></extra>",

        name="Detected anomalies"
    )
)

# STEP 8: Add zero threshold line

fig.add_vline(
    x=0,
    line_dash="dash",
    line_color="#FFFFFF",
    line_width=2,
    annotation_text="Normal / Anomaly boundary",
    annotation_position="top"
)

# STEP 9: Calculate dashboard statistics

total_comments = len(df)
total_anomalies = len(anomalies)
normal_observations = total_comments - total_anomalies

anomaly_percentage = (
    total_anomalies / total_comments * 100
    if total_comments > 0 else 0
)

# STEP 10: Create professional AI dashboard layout

fig.update_layout(

    title=dict(
        text=(
            "<b>AI TRUST & SAFETY | ANOMALY INTELLIGENCE</b>"
            "<br><sup>Isolation Forest • Unsupervised Machine Learning "
            "• 2026 Analytics Interface</sup>"
        ),
        x=0.5,
        font=dict(
            size=23,
            color="#FFFFFF"
        )
    ),

    template="plotly_dark",

    paper_bgcolor="#080D19",
    plot_bgcolor="#101A2B",

    height=850,
    width=1500,

    margin=dict(
        l=380,
        r=100,
        t=180,
        b=120
    ),

    xaxis=dict(
        title=dict(
            text="Anomaly Score  ← More Unusual | More Typical →",
            font=dict(size=15, color="#FFFFFF")
        ),
        showgrid=True,
        gridcolor="#26354A",
        zeroline=False
    ),

    yaxis=dict(
        title="Detected Comments",
        autorange="reversed",
        tickfont=dict(
            size=12,
            color="#E6EDF7"
        )
    ),

    legend=dict(
        title="Actual Category",
        bgcolor="#142033",
        bordercolor="#26354A",
        borderwidth=1,
        font=dict(color="#FFFFFF")
    ),

    hoverlabel=dict(
        bgcolor="#17243A",
        font_size=13,
        font_color="#FFFFFF"
    ),

    annotations=[
        dict(
            x=0.5,
            y=1.10,
            xref="paper",
            yref="paper",
            showarrow=False,
            align="center",
            text=(
                f"TOTAL COMMENTS: {total_comments} "
                f"&nbsp;&nbsp; | &nbsp;&nbsp; "
                f"ANOMALIES: {total_anomalies} "
                f"&nbsp;&nbsp; | &nbsp;&nbsp; "
                f"NORMAL OBSERVATIONS: {normal_observations} "
                f"&nbsp;&nbsp; | &nbsp;&nbsp; "
                f"ANOMALY RATE: {anomaly_percentage:.1f}%"
            ),
            font=dict(
                size=14,
                color="#00D4FF"
            )
        ),
        dict(
            x=0.5,
            y=-0.16,
            xref="paper",
            yref="paper",
            showarrow=False,
            text=(
                "AI INSIGHT: Lower anomaly scores indicate more unusual "
                "observations. An anomaly does not automatically mean "
                "malicious activity."
            ),
            font=dict(
                size=12,
                color="#AAB8CC"
            )
        )
    ]
)

# STEP 11: Display chart

fig.show()

# STEP 12: Save chart as interactive HTML

fig.write_html(
    "data/ai_anomaly_dashboard.html"
)

# STEP 13: Save top 10 anomaly records

top_anomalies.to_csv(
    "data/top_anomalies.csv",
    index=False
)

print("\nAI ANOMALY DASHBOARD CREATED SUCCESSFULLY!")

print("\nTOTAL COMMENTS:", total_comments)
print("ANOMALIES DETECTED:", total_anomalies)
print("NORMAL OBSERVATIONS:", normal_observations)
print("ANOMALY RATE:", round(anomaly_percentage, 2), "%")

print("\nFILES SAVED:")
print("1. data/ai_anomaly_dashboard.html")
print("2. data/top_anomalies.csv")
