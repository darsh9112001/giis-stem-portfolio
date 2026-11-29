import streamlit as st
import pandas as pd

st.set_page_config(page_title="IGCSE Weak-Spot Analyzer", page_icon="📚", layout="centered")

st.title("📚 IGCSE Weak-Spot & Revision Analyzer")
st.caption("Built for IGCSE Grade 10 Students | GIIS SMART Campus STEM Portfolio")
st.write("Log your past-paper or mock scores by chapter to automatically rank your weakest syllabus topics.")

if "scores" not in st.session_state:
    st.session_state.scores = [
        {"Subject": "Physics (0625)", "Topic": "Electromagnetism", "Marks": 14, "Total": 25, "Percentage": 56.0},
        {"Subject": "Chemistry (0620)", "Topic": "Organic Chemistry", "Marks": 19, "Total": 25, "Percentage": 76.0},
        {"Subject": "Math (0580)", "Topic": "Trigonometry", "Marks": 22, "Total": 25, "Percentage": 88.0},
    ]

with st.form("score_form", clear_on_submit=True):
    st.subheader("➕ Add a Past-Paper Topic Score")
    subject = st.selectbox(
        "IGCSE Subject",
        (
            "Physics (0625)",
            "Chemistry (0620)",
            "Biology (0610)",
            "Math (0580)",
            "Additional Math (0606)",
            "Computer Science (0478)",
            "Economics (0455)",
        ),
    )
    topic = st.text_input("Chapter / Topic Name (e.g., Electricity, Stoichiometry, Calculus)")
    col1, col2 = st.columns(2)
    with col1:
        marks = st.number_input("Marks Scored", min_value=0, max_value=200, value=18)
    with col2:
        total = st.number_input("Total Marks", min_value=1, max_value=200, value=25)

    submitted = st.form_submit_button("Add Topic Score")

if submitted:
    if not topic.strip():
        st.error("Please enter a chapter or topic name before adding.")
    elif marks > total:
        st.error("Marks scored cannot be greater than total marks.")
    else:
        pct = round((marks / total) * 100, 1)
        st.session_state.scores.append(
            {
                "Subject": subject,
                "Topic": topic.strip(),
                "Marks": marks,
                "Total": total,
                "Percentage": pct,
            }
        )
        st.success(f"Added {subject} — {topic.strip()}: {pct}%")

if st.session_state.scores:
    df = pd.DataFrame(st.session_state.scores)

    st.divider()

    # Summary KPI metrics
    avg_score = round(df["Percentage"].mean(), 1)
    weak_count = int((df["Percentage"] < 60).sum())
    best_row = df.sort_values(by="Percentage", ascending=False).iloc[0]

    m1, m2, m3 = st.columns(3)
    m1.metric("Overall Average", f"{avg_score}%")
    m2.metric("Urgent Topics (<60%)", f"{weak_count}")
    m3.metric("Strongest Topic", f"{best_row['Topic']} ({best_row['Percentage']}%)")

    st.subheader("📊 Topic Accuracy Overview (%)")
    chart_df = df.copy()
    chart_df["Label"] = chart_df["Subject"].str.slice(0, 8) + " | " + chart_df["Topic"]
    st.bar_chart(chart_df.set_index("Label")["Percentage"])

    st.subheader("🎯 Top 3 Priority Revision Topics")
    weakest = df.sort_values(by="Percentage", ascending=True).head(3)
    for _, row in weakest.iterrows():
        if row["Percentage"] < 60:
            badge = "🔴 Urgent: Re-read syllabus notes & solve 3 topical past papers"
        elif row["Percentage"] < 80:
            badge = "🟡 Moderate: Review mark-scheme keywords & timed questions"
        else:
            badge = "🟢 Strong: Maintain with weekly mixed-paper practice"
        st.write(f"**{row['Subject']} — {row['Topic']}** (`{row['Percentage']}%`): {badge}")

    st.subheader("📋 Full Score Log & Export")
    st.dataframe(df, use_container_width=True)

    col_dl, col_rst = st.columns(2)
    with col_dl:
        csv_data = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download Revision Report (CSV)",
            data=csv_data,
            file_name="igcse_revision_report.csv",
            mime="text/csv",
        )
    with col_rst:
        if st.button("🗑️ Clear All Scores"):
            st.session_state.scores = []
            st.rerun()
