import random
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Guru Nanak College — Student Performance Dashboard",
    layout="wide",
)

SUBJECTS = [
    "Machine_Learning",
    "Data_Analytics",
    "Operating_Systems",
    "Computer_Networks",
    "Compiler_Design",
]

NAME_POOL = [
    "Aarav Subramanian", "Harini Venkatesh", "Pranav Karthikeyan", "Kavya Sundaram",
    "Rohan Balasubramanian", "Divya Narayanan", "Siddharth Raghavan", "Ananya Krishnamurthy",
    "Varun Senthilkumar", "Meera Rajagopal", "Kiran Natarajan", "Shruti Parthasarathy",
    "Adithya Chandrasekaran", "Nandini Ramachandran", "Gautham Shanmugam", "Pooja Mahadevan",
    "Vikramaditya Suresh", "Keerthana Aravind", "Tarun Murugesan", "Sahana Viswanathan",
    "Nikhil Jayaraman", "Aishwarya Govindarajan", "Surya Prakash", "Janani Ranganathan",
    "Deepak Selvaraj", "Lavanya Sridhar", "Arjun Thyagarajan", "Preethi Kannan",
    "Manoj Padmanabhan", "Swathi Gopalakrishnan", "Abhishek Vaidyanathan", "Nithya Subbarao",
    "Dinesh Kalyanasundaram", "Gayathri Sankaran", "Karthik Venkataraman", "Nivetha Mohan",
    "Sanjay Balaji", "Pavithra Raman", "Harishankar Iyer", "Sneha Krishnan",
]


def build_roster(seed: int) -> pd.DataFrame:
    rng = random.Random(seed)
    names = rng.sample(NAME_POOL, 35)
    absent_indices = {6, 14, 23, 32}
    failing_profiles = {
        4: [34, 52, 48, 45, 50],
        10: [45, 36, 42, 49, 44],
        16: [53, 57, 38, 51, 49],
        20: [48, 51, 46, 35, 44],
        27: [42, 46, 44, 41, 33],
        31: [37, 44, 41, 43, 39],
        34: [51, 54, 49, 38, 47],
    }

    rows = []
    for idx, name in enumerate(names):
        reg_no = f"GNC{2401 + idx}"
        if idx in absent_indices:
            row = {"Reg_No": reg_no, "Student_Name": name, "Attendance": "Absent"}
            for subj in SUBJECTS:
                row[subj] = None
        elif idx in failing_profiles:
            row = {"Reg_No": reg_no, "Student_Name": name, "Attendance": "Present"}
            for subj, mark in zip(SUBJECTS, failing_profiles[idx]):
                row[subj] = mark
        else:
            row = {"Reg_No": reg_no, "Student_Name": name, "Attendance": "Present"}
            base = rng.randint(60, 96)
            for subj in SUBJECTS:
                row[subj] = max(40, min(100, base + rng.randint(-4, 4)))
        rows.append(row)

    df = pd.DataFrame(rows)
    for subj in SUBJECTS:
        df[subj] = pd.to_numeric(df[subj], errors="coerce")

    def classify_student(r):
        if r["Attendance"] == "Absent":
            return "Absent"
        if all(pd.notna(r[s]) and r[s] >= 40 for s in SUBJECTS):
            return "Pass"
        return "Fail"

    df["Result_Status"] = df.apply(classify_student, axis=1)
    df["Average_Marks"] = df[SUBJECTS].mean(axis=1).round(1)
    return df


if "roster_seed" not in st.session_state:
    st.session_state.roster_seed = 42
if "random_5" not in st.session_state:
    st.session_state.random_5 = []
if "feedback_df" not in st.session_state:
    st.session_state.feedback_df = pd.DataFrame(
        [
            {"Reg_No": "GNC2405", "Student_Name": "Sample Student 1", "Failed_Subjects": "Machine_Learning", "Reason": "Concept Difficulty", "Support_Needed": "Extra problem-solving lab"},
            {"Reg_No": "GNC2411", "Student_Name": "Sample Student 2", "Failed_Subjects": "Data_Analytics", "Reason": "Time Management", "Support_Needed": "Past paper revision sessions"},
        ]
    )

df = build_roster(st.session_state.roster_seed)

if not st.session_state.random_5 or len(st.session_state.random_5) != 5:
    st.session_state.random_5 = random.sample(df["Student_Name"].tolist(), 5)

# Top Header & Roster Controls
h_col1, h_col2, h_col3 = st.columns([5, 1.5, 1.5])
with h_col1:
    st.title("Guru Nanak College — Student Performance Dashboard")
    st.caption("35-Student Cohort Overview | Pass Mark: 40 per Subject")
with h_col2:
    if st.button("Shuffle All 35 Names", use_container_width=True):
        st.session_state.roster_seed += 1
        st.session_state.random_5 = random.sample(
            build_roster(st.session_state.roster_seed)["Student_Name"].tolist(), 5
        )
        st.rerun()
with h_col3:
    if st.button("Pick 5 Random", use_container_width=True):
        st.session_state.random_5 = random.sample(df["Student_Name"].tolist(), 5)
        st.rerun()

# 6 KPI Cards
total_students = len(df)
attended = int((df["Attendance"] == "Present").sum())
absent = int((df["Attendance"] == "Absent").sum())
passed = int((df["Result_Status"] == "Pass").sum())
failed = int((df["Result_Status"] == "Fail").sum())
pass_pct = (passed / attended * 100) if attended else 0.0

k1, k2, k3, k4, k5, k6 = st.columns(6)
k1.metric("Total Students", total_students)
k2.metric("Attended Exam", attended, f"{attended / total_students * 100:.1f}%")
k3.metric("Absent", absent)
k4.metric("Passed", passed)
k5.metric("Failed", failed)
k6.metric("Overall Pass %", f"{pass_pct:.1f}%", "of attended")

st.divider()

# Random 5 Spotlight + Student Selector
left_panel, right_panel = st.columns([1.3, 2.7])

with left_panel:
    st.subheader("Random 5-Student Spotlight")
    sample_df = df[df["Student_Name"].isin(st.session_state.random_5)]
    sample_avg = sample_df[SUBJECTS].stack().mean()
    st.metric("Random 5 Sample Average", f"{sample_avg:.1f} / 100")

    selected_student = st.radio(
        "Click a student from the Random 5 to inspect subject marks:",
        options=["All 35 Students (Cohort View)"] + st.session_state.random_5,
    )

    extra_pick = st.selectbox(
        "Or pick any student from all 35:",
        options=[""] + df["Student_Name"].tolist(),
        format_func=lambda x: "Search / select from all 35..." if x == "" else x,
    )
    active_student = extra_pick if extra_pick else (
        None if selected_student == "All 35 Students (Cohort View)" else selected_student
    )

with right_panel:
    st.subheader("Subject-Wise Performance")
    class_means = df[SUBJECTS].mean()

    if active_student:
        stu_row = df[df["Student_Name"] == active_student].iloc[0]
        st.info(
            f"**{stu_row['Student_Name']}** ({stu_row['Reg_No']}) — "
            f"Attendance: **{stu_row['Attendance']}** | Status: **{stu_row['Result_Status']}** | "
            f"Avg: **{stu_row['Average_Marks']}**"
        )
        comp_df = pd.DataFrame({
            "Subject": SUBJECTS,
            "Selected Student": [stu_row[s] if pd.notna(stu_row[s]) else 0 for s in SUBJECTS],
            "Class Average": [round(class_means[s], 1) for s in SUBJECTS],
        }).melt(id_vars="Subject", var_name="Series", value_name="Marks")

        fig_stu = px.bar(
            comp_df,
            x="Subject",
            y="Marks",
            color="Series",
            barmode="group",
            range_y=[0, 105],
        )
        fig_stu.add_hline(y=40, line_dash="dash", line_color="red", annotation_text="Pass (40)")
        st.plotly_chart(fig_stu, use_container_width=True)
    else:
        melted = df.melt(
            id_vars=["Reg_No", "Student_Name", "Attendance"],
            value_vars=SUBJECTS,
            var_name="Subject",
            value_name="Marks",
        )
        melted["Sub_Status"] = melted.apply(
            lambda r: "Absent" if pd.isna(r["Marks"]) else ("Pass" if r["Marks"] >= 40 else "Fail"),
            axis=1,
        )
        counts_df = melted.groupby(["Subject", "Sub_Status"], as_index=False)["Reg_No"].count()
        fig_subj = px.bar(
            counts_df,
            x="Subject",
            y="Reg_No",
            color="Sub_Status",
            barmode="stack",
            labels={"Reg_No": "Students"},
        )
        st.plotly_chart(fig_subj, use_container_width=True)

st.divider()

# Donut Chart + Failed Student Feedback Form
c1, c2 = st.columns([1.2, 2.8])

with c1:
    st.subheader("Cohort Outcome")
    status_counts = df["Result_Status"].value_counts().reset_index()
    status_counts.columns = ["Result_Status", "Count"]
    fig_donut = px.pie(status_counts, names="Result_Status", values="Count", hole=0.55)
    st.plotly_chart(fig_donut, use_container_width=True)

with c2:
    st.subheader("Failed Student Feedback Form & Responses")
    failed_students = df[df["Result_Status"] == "Fail"]

    with st.form("failed_student_form"):
        f_col1, f_col2 = st.columns(2)
        with f_col1:
            f_student = st.selectbox(
                "Select Failed Student",
                options=failed_students["Student_Name"].tolist(),
            )
            f_reason = st.selectbox(
                "Primary Reason for Failure",
                ["Concept Difficulty", "Lack of Preparation", "Time Management", "Health / Personal Issue"],
            )
        with f_col2:
            stu_record = failed_students[failed_students["Student_Name"] == f_student].iloc[0]
            auto_failed_subjs = [s for s in SUBJECTS if pd.notna(stu_record[s]) and stu_record[s] < 40]
            f_subjects = st.multiselect(
                "Failed Subject(s)",
                options=SUBJECTS,
                default=auto_failed_subjs,
            )
            f_support = st.text_input("Remedial Support Needed", placeholder="e.g., Extra tutorials, practice tests")

        submitted = st.form_submit_button("Submit Feedback")
        if submitted:
            new_entry = pd.DataFrame([{
                "Reg_No": stu_record["Reg_No"],
                "Student_Name": f_student,
                "Failed_Subjects": ", ".join(f_subjects) if f_subjects else "General",
                "Reason": f_reason,
                "Support_Needed": f_support or "Faculty mentoring",
            }])
            st.session_state.feedback_df = pd.concat([st.session_state.feedback_df, new_entry], ignore_index=True)
            st.success(f"Feedback recorded for {f_student}.")

    st.dataframe(st.session_state.feedback_df, use_container_width=True, hide_index=True)

st.divider()
st.subheader("Complete 35-Student Roster")
st.dataframe(df, use_container_width=True, hide_index=True)