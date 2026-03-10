import streamlit as st
import pandas as pd
from datetime import date

## HOME PAGE
def home_page():
    st.title('Weekly Planner')
    st.caption('Plan your Work, Homework, Schedules, priorities, and more!')
    
    col1,col2,col3 = st.columns(3)
   
    with col1:
        st.metric("Total Tasks", len(st.session_state.tasks))

    with col2:
        st.metric("Completed Tasks", sum(t["done"] for t in st.session_state.tasks))

    with col3:
        st.metric(
            "Pending Tasks",
            len(st.session_state.tasks)
            - sum(t["done"] for t in st.session_state.tasks),
        )

## TASK PAGE
def task_page():
    st.title('Add Task')

    with st.form('task_form'):
        task_name = st.text_input('Task Name: ')

        task_categories = st.selectbox(
            'Categories',
            ['Other','Work', 'Physical', 'Education', 'Leisure', 'Personal']
        )

        study_hours = st.slider(
            'Estimated Study Hours',
            1,
            24
        )

        due_date = st.date_input(
            'Due Date',
            date.today()
        )
        notes = st.text_area('Notes')
        submit = st.form_submit_button('Add Task')

        if submit:

            task = {
                'task' : task_name,
                'categories' : task_categories,
                'hours' : study_hours,
                'due date' : due_date,
                'notes' : notes,
                'done' : False 
            }
            st.session_state.tasks.append(task)
            st.success('Task added Succecssfully!')


## View Task
def view_task():
    st.title('Your Tasks')

    if len(st.session_state.tasks) == 0:
        st.warning("No tasks added yet.")
    else:
        df = pd.DataFrame(st.session_state.tasks)

        edited_df = st.data_editor(
            df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "done": st.column_config.CheckboxColumn("Done")
            }
        )

        if st.button("Save Changes"):
            st.session_state.tasks = edited_df.to_dict("records")
            st.success("Changes saved!")


## Statistics
def statistics():
    st.title("Statistics Dashboard")

    if len(st.session_state.tasks) == 0:
        st.warning("Add tasks to see statistics.")
        return

    df = pd.DataFrame(st.session_state.tasks)

    df['hours'] = pd.to_numeric(df['hours'], errors='coerce').fillna(0)

    st.subheader("Task Hours by Category")
    subject_hours = df.groupby("categories")["hours"].sum()
    if not subject_hours.empty:
        st.bar_chart(subject_hours)
    else:
        st.warning("No hours data to display.")

    st.subheader("Completion Rate")
    completion_rate = df["done"].sum() / len(df)
    st.metric("Completion Rate", f"{completion_rate*100:.0f}%")
    st.progress(completion_rate)



## About Page
def about_page():
    st.title("About The Planner Website")

    st.image("task-management-32-1.png", caption="Weekly Planner Overview")

    st.markdown("""
    **What the app does:**  

    The app helps users manage tasks, and this also allows the user to tract and monitor their work hours and 
    compliation rates, as a way to know if whether they accomplish their weekly tasks or not. This website allows 
    users to add tasks that consist of different categories, set due dates, the number of hours they expected to 
    accomplish, and the notes to self. the website also provides statistics on the number of hours per category and
    the task completion rate.                
    
                

    **Target users:**  
    - Students 
    - Profesionals       
    - Anyone who wants to manage their activities      



    **Inputs collected:**  
    - Task Name  
    - Task Categories
    - Estimated Task Hours  
    - Due Date  
    - Notes  
    - Completion status  

    **Outputs shown:**  
    - Task table  
    - Metrics: Total tasks, Completed tasks, Pending tasks  
    - Bar chart of study hours by category  
    - Completion rate with progress bar
    """)


st.set_page_config(page_title='Planner', layout = 'centered')
st.sidebar.title('Planner')
if "tasks" not in st.session_state:
    st.session_state.tasks = []

pages = st.sidebar.radio(
    "Navigation",
    ['Home Page', 'Tasks', 'About']
)

if pages == 'Home Page':
    home_page()
elif pages == 'Tasks':
    tab1, tab2, tab3 = st.tabs(['Add Task', 'View Task', 'Task Statistics'])
    with tab1:
        task_page()
    with tab2:
        view_task()
    with tab3:
        statistics() 
elif pages == 'About':
    about_page()
    
