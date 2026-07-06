import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
# ==========================
# Page Configuration
# ==========================
st.set_page_config(
    page_title="Task Flow",
    page_icon="📋",
    layout="wide"
)
st.markdown("""
<style>

/* =========================
   Main Background
========================= */
.stApp{
    background: linear-gradient(135deg,#F8FAFC,#EEF4FF);
}

/* =========================
   Sidebar
========================= */
section[data-testid="stSidebar"]{
    background: linear-gradient(180deg,#0F172A,#1E3A8A);
}

section[data-testid="stSidebar"] *{
    color: #FFFFFF !important;
}

/* =========================
   Metric Cards
========================= */
div[data-testid="metric-container"]{
    background: white;
    border: 1px solid #E5E7EB;
    border-radius: 18px;
    padding: 18px;
    box-shadow: 0 8px 18px rgba(0,0,0,0.08);
}

/* =========================
   Buttons
========================= */
.stButton > button{
    width: 100%;
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px;
    font-weight: bold;
}

.stButton > button:hover{
    background: #1D4ED8;
}

/* =========================
   Text Inputs
========================= */
.stTextInput input{
    border-radius: 10px;
}

.stTextArea textarea{
    border-radius: 10px;
}

.stSelectbox div[data-baseweb="select"]{
    border-radius: 10px;
}

/* =========================
   DataFrame
========================= */
[data-testid="stDataFrame"]{
    border-radius: 12px;
    border: 1px solid #E5E7EB;
}

/* =========================
   Headers
========================= */
h1{
    color:#0F172A;
}

h2,h3{
    color:#1E3A8A;
}
            /* Force text visibility */
h1, h2, h3, p,
div[data-testid="metric-container"] label,
div[data-testid="metric-container"] div {
    color: #111827 !important;
    opacity: 1 !important;
}

div[data-testid="metric-container"] {
    background: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)

# ==========================
# Database Connection
# ==========================
conn = sqlite3.connect("taskflow.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    department TEXT
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    description TEXT,
    employee_id INTEGER,
    priority TEXT,
    status TEXT,
    due_date TEXT
)
""")
conn.commit()

# ==========================
# Sidebar
# ==========================
st.sidebar.title("📋 Task Flow")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "👤 Employees",
        "📋 Tasks",
        "📊 Reports"
    ]
)

# ==========================
# ==========================
# ==========================
# Dashboard
# ==========================
if menu == "🏠 Dashboard":

    # Dashboard Statistics
    cursor.execute("SELECT COUNT(*) FROM employees")
    total_employees = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Completed'")
    completed_tasks = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Pending'")
    pending_tasks = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='In Progress'")
    progress_tasks = cursor.fetchone()[0]

    st.title("📋 Task Flow Management System")
    st.caption("Employee Task Monitoring & Performance Dashboard")
    st.markdown("""
    <div style="
    background: linear-gradient(90deg, #2563EB, #1E40AF);
    padding:20px;
    border-radius:15px;
    color:#FFFFFF;
    opacity:1;
        margin-bottom:20px;
        box-shadow:0 4px 12px rgba(0,0,0,0.15);
    ">
        <h2 style="margin:0;">🚀 Welcome to Task Flow Management System</h2>
        <p style="margin-top:8px;font-size:16px;">
        Manage employees, assign tasks, monitor progress, and improve productivity from one dashboard.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("👨 Employees", total_employees)

    with col2:
        st.metric("📋 Total Tasks", total_tasks)

    with col3:
        st.metric("✅ Completed", completed_tasks)

    with col4:
        st.metric("⏳ Pending", pending_tasks)

    st.divider()

    st.subheader("📊 System Status")

    col_left, col_right = st.columns([2, 1])

    with col_left:

        if total_tasks == 0:
            st.warning("⚠️ No tasks available in the system.")

        else:
            st.success(f"✅ Completed Tasks : {completed_tasks}")
            st.info(f"📋 Pending Tasks : {pending_tasks}")
            st.info(f"🚀 In Progress Tasks : {progress_tasks}")

    with col_right:

        completion_rate = 0

        if total_tasks > 0:
            completion_rate = int((completed_tasks / total_tasks) * 100)

        st.metric("🎯 Completion Rate", f"{completion_rate}%")

        st.progress(completion_rate / 100)
        st.divider()

    st.subheader("📊 Task Status Overview")

    chart_data = {
        "Status": ["Completed", "Pending", "In Progress"],
        "Tasks": [completed_tasks, pending_tasks, progress_tasks]
    }

    chart_df = pd.DataFrame(chart_data)

    fig = px.pie(
        chart_df,
        values="Tasks",
        names="Status",
        hole=0.45,
        title="Task Status Distribution"
    )

    fig.update_layout(
        height=400,
        title_x=0.5
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()
    

    st.subheader("📌 Quick Summary")

    col_a, col_b = st.columns(2)

    with col_a:
        st.info(f"👨 Total Employees : {total_employees}")
        st.info(f"📋 Total Tasks : {total_tasks}")

    with col_b:
        st.success(f"✅ Completed : {completed_tasks}")
        st.warning(f"🚀 In Progress : {progress_tasks}")

    st.caption("© 2026 Task Flow Management System | Developed by Tanzeela Shahzadi")

# ==========================
# ==========================
# Employees
# ==========================
elif menu == "👤 Employees":

    st.title("👤 Employee Management")

    name = st.text_input("Employee Name")
    email = st.text_input("Email")

    department = st.selectbox(
        "Department",
        ["IT", "HR", "Finance", "Marketing"]
    )

    if st.button("➕ Add Employee"):

        if name and email:

            cursor.execute(
                "SELECT * FROM employees WHERE email = ?",
                (email,)
            )

            existing_employee = cursor.fetchone()

            if existing_employee:
                st.error("❌ Employee with this email already exists!")

            else:
                cursor.execute(
                    "INSERT INTO employees (name, email, department) VALUES (?, ?, ?)",
                    (name, email, department)
                )

                conn.commit()

                st.success(f"✅ Employee '{name}' added successfully!")

        else:
            st.error("Please fill all required fields.")

    st.subheader("📋 Employee List")

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()

    if employees:

        df = pd.DataFrame(
            employees,
            columns=["ID", "Name", "Email", "Department"]
        )

        st.dataframe(df, use_container_width=True)

    else:
        st.info("No employees found.") 

    st.divider()

    st.subheader("✏️ Edit Employee")

    cursor.execute("SELECT id, name FROM employees")
    employee_data = cursor.fetchall()

    if employee_data:

        employee_options = {
            f"{emp[0]} - {emp[1]}": emp[0]
            for emp in employee_data
        }

        selected_employee = st.selectbox(
            "Select Employee",
            list(employee_options.keys())
        )

        employee_id = employee_options[selected_employee]

        cursor.execute(
            "SELECT name, email, department FROM employees WHERE id = ?",
            (employee_id,)
        )

        employee = cursor.fetchone()

        departments = ["IT", "HR", "Finance", "Marketing"]

        new_name = st.text_input(
            "Employee Name",
            value=employee[0],
            key="edit_name"
        )

        new_email = st.text_input(
            "Email",
            value=employee[1],
            key="edit_email"
        )

        new_department = st.selectbox(
            "Department",
            departments,
            index=departments.index(employee[2]),
            key="edit_department"
        )

        if st.button("💾 Update Employee"):

            cursor.execute(
                """
                UPDATE employees
                SET name = ?, email = ?, department = ?
                WHERE id = ?
                """,
                (
                    new_name,
                    new_email,
                    new_department,
                    employee_id
                )
            )

            conn.commit()

            st.success("✅ Employee Updated Successfully!")

            st.rerun()

    else:
        st.info("No Employees Available")
        st.divider()
    st.subheader("🗑️ Delete Employee")
    cursor.execute("SELECT id, name FROM employees")
    delete_employees = cursor.fetchall()

    if delete_employees:

        employee_options = {
            f"{emp[0]} - {emp[1]}": emp[0]
            for emp in delete_employees
        }

        selected_employee = st.selectbox(
            "Select Employee to Delete",
            list(employee_options.keys()),
            key="delete_employee"
        )

        if st.button("🗑️ Delete Employee"):

            employee_id = employee_options[selected_employee]
                        # Check if employee has assigned tasks
            cursor.execute(
                "SELECT COUNT(*) FROM tasks WHERE employee_id = ?",
                (employee_id,)
            )

            task_count = cursor.fetchone()[0]

            if task_count > 0:
                st.error(
                    "❌ This employee cannot be deleted because tasks are assigned to them."
                )

            else:
                cursor.execute(
                    "DELETE FROM employees WHERE id = ?",
                    (employee_id,)
                )

                conn.commit()

                st.success("✅ Employee Deleted Successfully!")

                st.rerun()

# Tasks

elif menu == "📋 Tasks":

    st.title("📋 Task Management")

    # Task Title
    task_name = st.text_input("Task Title")

    # Task Description
    description = st.text_area("Task Description")

    # Load Employees from Database
    cursor.execute("SELECT id, name FROM employees")
    employee_list = cursor.fetchall()

    employee_names = [emp[1] for emp in employee_list]

    # Assign Employee
    assign_to = st.selectbox(
        "Assign Employee",
        employee_names
    )

    # Priority
    priority = st.selectbox(
        "Priority",
        ["High", "Medium", "Low"]
    )

    # Status
    status = st.selectbox(
        "Status",
        ["Pending", "In Progress", "Completed"]
    )

    # Due Date
    due_date = st.date_input("Due Date")

    # Create Button
    if st.button("✅ Create Task"):

        if task_name and description:

            employee_id = None

            for emp in employee_list:
                if emp[1] == assign_to:
                    employee_id = emp[0]
                    break

            cursor.execute("""
                INSERT INTO tasks
                (title, description, employee_id, priority, status, due_date)
                VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                task_name,
                description,
                employee_id,
                priority,
                status,
                str(due_date)
            ))

            conn.commit()

            st.success("✅ Task Created Successfully!")
       
        else:
            st.error("Please fill all required fields.")
#    st.divider()

    st.subheader("📋 All Tasks")
    search = st.text_input("🔍 Search Task by Title")
    status_filter = st.selectbox(
        "📌 Filter by Status",
        ["All", "Pending", "In Progress", "Completed"]
    )
    if search and status_filter != "All":

        cursor.execute("""
            SELECT
                tasks.id,
                tasks.title,
                tasks.description,
                employees.name,
                tasks.priority,
                tasks.status,
                tasks.due_date
            FROM tasks
            LEFT JOIN employees
            ON tasks.employee_id = employees.id
            WHERE tasks.title LIKE ?
            AND tasks.status = ?
        """, ('%' + search + '%', status_filter))

    elif search:

        cursor.execute("""
            SELECT
                tasks.id,
                tasks.title,
                tasks.description,
                employees.name,
                tasks.priority,
                tasks.status,
                tasks.due_date
            FROM tasks
            LEFT JOIN employees
            ON tasks.employee_id = employees.id
            WHERE tasks.title LIKE ?
        """, ('%' + search + '%',))

    elif status_filter != "All":

        cursor.execute("""
            SELECT
                tasks.id,
                tasks.title,
                tasks.description,
                employees.name,
                tasks.priority,
                tasks.status,
                tasks.due_date
            FROM tasks
            LEFT JOIN employees
            ON tasks.employee_id = employees.id
            WHERE tasks.status = ?
        """, (status_filter,))

    else:

        cursor.execute("""
            SELECT
                tasks.id,
                tasks.title,
                tasks.description,
                employees.name,
                tasks.priority,
                tasks.status,
                tasks.due_date
            FROM tasks
            LEFT JOIN employees
            ON tasks.employee_id = employees.id
        """)

    task_data = cursor.fetchall()

    if task_data:

        df = pd.DataFrame(
            task_data,
            columns=[
                "Task ID",
                "Task Title",
                "Description",
                "Assigned To",
                "Priority",
                "Status",
                "Due Date"
            ]
        )

        st.dataframe(df, use_container_width=True)

    else:
        
        st.info("No Tasks Available")

    # ==========================
    # Edit Task
    # ==========================

    st.divider()
    st.subheader("✏️ Edit Task")

    cursor.execute("SELECT id, title FROM tasks")
    edit_tasks = cursor.fetchall()

    if edit_tasks:

        task_options = {
            f"{task[0]} - {task[1]}": task[0]
            for task in edit_tasks
        }

        selected_task = st.selectbox(
            "Select Task",
            list(task_options.keys()),
            key="edit_task"
        )

        task_id = task_options[selected_task]

        cursor.execute("""
            SELECT
                title,
                description,
                employee_id,
                priority,
                status,
                due_date
            FROM tasks
            WHERE id = ?
        """, (task_id,))

        task = cursor.fetchone()

        if task:

            new_title = st.text_input(
                "Task Title",
                value=task[0],
                key="edit_title"
            )

            new_description = st.text_area(
                "Task Description",
                value=task[1],
                key="edit_description"
            )

            employee_index = 0

            for i, emp in enumerate(employee_list):
                if emp[0] == task[2]:
                    employee_index = i
                    break

            selected_employee = st.selectbox(
                "Assign Employee",
                employee_names,
                index=employee_index,
                key="edit_employee"
            )

            priorities = ["High", "Medium", "Low"]

            new_priority = st.selectbox(
                "Priority",
                priorities,
                index=priorities.index(task[3]),
                key="edit_priority"
            )

            statuses = ["Pending", "In Progress", "Completed"]

            new_status = st.selectbox(
                "Status",
                statuses,
                index=statuses.index(task[4]),
                key="edit_status"
            )

            from datetime import datetime

            new_due_date = st.date_input(
                "Due Date",
                value=datetime.strptime(task[5], "%Y-%m-%d").date(),
                key="edit_due_date"
            )

            if st.button("💾 Update Task"):

                employee_id = None

                for emp in employee_list:
                    if emp[1] == selected_employee:
                        employee_id = emp[0]
                        break

                cursor.execute("""
                    UPDATE tasks
                    SET title = ?,
                        description = ?,
                        employee_id = ?,
                        priority = ?,
                        status = ?,
                        due_date = ?
                    WHERE id = ?
                """, (
                    new_title,
                    new_description,
                    employee_id,
                    new_priority,
                    new_status,
                    str(new_due_date),
                    task_id
                ))

                conn.commit()

                st.success("✅ Task Updated Successfully!")

                st.rerun()

        else:
            st.warning("⚠️ Task not found.")

    else:
        st.info("No Tasks Available to Edit")
    cursor.execute("SELECT id, title FROM tasks")
    tasks = cursor.fetchall()

    if tasks:

        task_options = {}

        for task in tasks:
            task_options[f"{task[0]} - {task[1]}"] = task[0]

        selected_task = st.selectbox(
            "Select Task to Delete",
            list(task_options.keys())
        )

        if st.button("🗑️ Delete Task"):

            task_id = task_options[selected_task]

            cursor.execute(
                "DELETE FROM tasks WHERE id = ?",
                (task_id,)
            )

            conn.commit()

            st.success("✅ Task Deleted Successfully!")

            st.rerun()

    else:
        st.info("No Task Available")

# Reports
# ==========================
elif menu == "📊 Reports":

    st.title("📊 Reports")
    st.caption("Visual insights and performance analysis of employees and tasks.")

    # Total Tasks
    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    # Completed Tasks
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Completed'")
    completed_tasks = cursor.fetchone()[0]

    # Pending Tasks
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Pending'")
    pending_tasks = cursor.fetchone()[0]
    # In Progress Tasks
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='In Progress'")
    progress_tasks = cursor.fetchone()[0]

    # Completion Rate
    if total_tasks > 0:
        completion_rate = int((completed_tasks / total_tasks) * 100)
    else:
        completion_rate = 0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📋 Total Tasks", total_tasks)

    with col2:
        st.metric("✅ Completed", completed_tasks)

    with col3:
        st.metric("⏳ Pending", pending_tasks)

    st.subheader("Completion Progress")
    st.progress(completion_rate)

    st.write(f"**Completion Rate:** {completion_rate}%") 
    st.divider()
    
    st.subheader("📊 Task Status Distribution")

    report_df = pd.DataFrame(
        {
            "Status": ["Completed", "Pending", "In Progress"],
            "Tasks": [completed_tasks, pending_tasks, progress_tasks]
        }
    )

    fig = px.pie(
        report_df,
        names="Status",
        values="Tasks",
        hole=0.45,
        title="Overall Task Distribution"
    )

    fig.update_layout(title_x=0.5)

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("📊 Task Status Comparison")

    status_df = pd.DataFrame(
        {
            "Status": ["Completed", "Pending", "In Progress"],
            "Tasks": [completed_tasks, pending_tasks, progress_tasks]
        }
    )

    fig = px.bar(
        status_df,
        x="Status",
        y="Tasks",
        text="Tasks",
        title="Task Status Comparison"
    )

    fig.update_traces(textposition="outside")

    fig.update_layout(
        title_x=0.5,
        xaxis_title="Task Status",
        yaxis_title="Number of Tasks"
    )

    st.plotly_chart(fig, use_container_width=True)