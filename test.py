import streamlit as st
import pandas as pd
import datetime
import time

st.set_page_config(page_title="Student Study Planner", layout="wide")

# SIDEBAR NAVIGATION
page = st.sidebar.radio("Navigation", ["Home", "Create Study Plan", "Dashboard", "Feedback", "About"])

# HOME PAGE
if page == "Home":
    st.title("📚 Student Study Planner")
    st.header("Welcome!")

    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135755.png", width=200)

    st.write("This app helps students organize their study schedule.")

    if st.button("Start Planning"):
        st.success("Go to 'Create Study Plan' from the sidebar!")

    st.divider()

    st.subheader("Features")

    st.markdown("""
    - Create study schedules  
    - Track study progress  
    - Get productivity insights  
    """)

# CREATE STUDY PLAN
elif page == "Create Study Plan":

    st.title("📝 Create Study Plan")

    name = st.text_input("Student Name")

    subject = st.selectbox(
        "Select Subject",
        ["Math", "Science", "Programming", "History", "English"]
    )

    difficulty = st.slider("Difficulty Level", 1, 10)

    study_hours = st.number_input("Hours to Study", 1, 10)

    study_date = st.date_input("Select Study Date")

    study_time = st.time_input("Study Time")

    topics = st.multiselect(
        "Topics to Cover",
        ["Lesson 1", "Lesson 2", "Lesson 3", "Review", "Practice"]
    )

    study_mode = st.radio(
        "Preferred Study Mode",
        ["Solo", "Group", "Online"]
    )

    notes = st.text_area("Extra Notes")

    uploaded_file = st.file_uploader("Upload Study Materials")

    if st.checkbox("Confirm Study Plan"):
        st.info("Plan ready to submit")

    if st.button("Save Plan"):

        with st.spinner("Saving your plan..."):
            time.sleep(2)

        st.success("Study Plan Saved!")

        progress = st.progress(0)

        for i in range(100):
            time.sleep(0.01)
            progress.progress(i + 1)

        st.balloons()

# DASHBOARD
elif page == "Dashboard":

    st.title("📊 Study Dashboard")

    tab1, tab2, tab3 = st.tabs(["Overview", "Schedule", "Statistics"])

    with tab1:
        st.metric("Total Study Hours", "15", "+3")

        st.metric("Completed Sessions", "5", "+1")

    with tab2:

        data = {
            "Subject": ["Math", "Science", "Programming"],
            "Hours": [3, 4, 5]
        }

        df = pd.DataFrame(data)

        st.dataframe(df)

        st.table(df)

    with tab3:

        chart_data = pd.DataFrame({
            "Study Hours": [2,3,4,5,3]
        })

        st.line_chart(chart_data)

        st.bar_chart(chart_data)

# FEEDBACK
elif page == "Feedback":

    st.title("💬 Feedback Form")

    satisfaction = st.select_slider(
        "How satisfied are you?",
        options=["Very Bad","Bad","Okay","Good","Excellent"]
    )

    rating = st.slider("Rate the App",1,5)

    comment = st.text_area("Your Comments")

    recommend = st.radio(
        "Would you recommend this app?",
        ["Yes","No"]
    )

    if st.button("Submit Feedback"):
        st.success("Thanks for your feedback!")

# ABOUT PAGE
elif page == "About":

    st.title("ℹ About This App")

    with st.expander("What does the app do?"):
        st.write("""
        The Student Study Planner helps students organize and manage their study schedules.
        It allows users to create study plans, track progress, and visualize study time.
        """)

    with st.expander("Target Users"):
        st.write("""
        - High school students  
        - College students  
        - Self-learners preparing for exams
        """)

    with st.expander("Inputs and Outputs"):

        st.write("Inputs collected:")
        st.write("""
        - Student name  
        - Subject  
        - Study hours  
        - Study date and time  
        - Topics to cover  
        - Notes and uploaded files
        """)

        st.write("Outputs shown:")
        st.write("""
        - Study plan confirmation  
        - Dashboard metrics  
        - Charts and tables showing study progress
        """)
