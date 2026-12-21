
import streamlit as st
import requests

# FastAPI Base URL
# BASE_URL = "http://127.0.0.1:8000/api"
BASE_URL = "https://fastapi-streamlit-student-management.onrender.com/api"

st.set_page_config(page_title="Student Management", page_icon="🎓")

st.title("🎓 Student Management System")

menu = st.sidebar.selectbox(
    "Select Operation",
    ["Get All Students", "Get Student By ID",
     "Create Student", "Update Student", "Delete Student"]
)

# GET ALL STUDENTS
if menu == "Get All Students":

    st.header("Get All Students")

    if st.button("Fetch Students"):
        response = requests.get(f"{BASE_URL}/students")

        if response.status_code == 200:
            st.success("Students Retrieved Successfully")
            st.json(response.json())
        else:
            st.error(response.text)


# GET STUDENT BY ID
elif menu == "Get Student By ID":

    st.header("Get Student By ID")

    student_id = st.number_input("Enter Student ID", min_value=1, step=1)

    if st.button("Get Student"):
        response = requests.get(
            f"{BASE_URL}/students/{student_id}"
        )

        if response.status_code == 200:
            st.success("Student Found")
            st.json(response.json())
        else:
            st.error(response.text)


# CREATE STUDENT
elif menu == "Create Student":

    st.header("Create New Student")

    with st.form("create_student_form"):

        student_id = st.number_input("Student ID", min_value=1, max_value=999, step=1)
        name = st.text_input("Student Name")
        course = st.text_input("Course")
        fee = st.number_input("Fee", min_value=1, step=1)

        submit = st.form_submit_button("Create Student")

        if submit:

            data = {
                "ID": student_id,
                "NAME": name,
                "COURSE": course,
                "FEE": fee
            }

            response = requests.post(
                f"{BASE_URL}/student",
                json=data
            )

            if response.status_code == 201:
                st.success("Student Created Successfully!")
                st.json(response.json())
            else:
                st.error(response.text)


# UPDATE STUDENT
elif menu == "Update Student":

    st.header("Update Student Details")

    with st.form("update_student_form"):

        student_id = st.number_input("Enter Student ID to Update", min_value=1, step=1)
        name = st.text_input("Updated Name")
        course = st.text_input("Updated Course")
        fee = st.number_input("Updated Fee", min_value=1, step=1)

        submit = st.form_submit_button("Update Student")

        if submit:

            data = {
                "ID": student_id,
                "NAME": name,
                "COURSE": course,
                "FEE": fee
            }

            response = requests.put(
                f"{BASE_URL}/student/{student_id}/update",
                json=data
            )

            if response.status_code == 200:
                st.success("Student Updated Successfully!")
                st.json(response.json())
            else:
                st.error(response.text)


# DELETE STUDENT
elif menu == "Delete Student":

    st.header("Delete Student")

    student_id = st.number_input("Enter Student ID to Delete", min_value=1, step=1)

    if st.button("Delete Student"):

        response = requests.delete(
            f"{BASE_URL}/student/{student_id}/delete"
        )

        if response.status_code == 200:
            st.success("Student Deleted Successfully!")
            st.json(response.json())
        else:
            st.error(response.text)
