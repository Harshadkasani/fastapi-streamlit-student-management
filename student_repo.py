import mysql.connector
import os 
from dotenv import load_dotenv
load_dotenv()


def get_connection_to_database():
    return mysql.connector.connect(
        host = "gateway01.ap-northeast-1.prod.aws.tidbcloud.com",
        port = 4000,
        user = "3V1MyPPs7yr2ra1.root",
        password = os.getenv("DB_PASSWORD"),
        database = "nareshit"
    )

            # retrive all students in connected database using get method
def get_students():
    connection = get_connection_to_database()
    cursor = connection.cursor(dictionary=True)

    get_query = "select * from student_courses"
    cursor.execute(get_query)
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return {
        "success": True,
        "message": "students fetch succesfully",
        "data" : students
    }

def get_student_byID(ID):
    connection = get_connection_to_database()
    cursor = connection.cursor(dictionary=True)

    get_query = "SELECT * from student_courses WHERE ID = %s"
    cursor.execute(get_query,(ID,))
    student_by_id = cursor.fetchall()

    cursor.close()
    connection.close()

    return {
        "success": True,
        "message": "students fetch succesfully By ID",
        "data" : student_by_id
    }

            # insert student record

def insert_student(student):
    connection = get_connection_to_database()
    cursor = connection.cursor()

    insert_query = "INSERT INTO student_courses(ID,NAME,COURSE,FEE) VALUES(%s,%s,%s,%s)"
    cursor.execute( insert_query,(student.ID,student.NAME,student.COURSE,student.FEE))
    connection.commit()

    cursor.close()
    connection.close()

    return {
            "success": True,
            "message": "students inserted succesfully",
            "data" : student
        }
    
             # update student using PUT method

def update_student(id,student):
    connection = get_connection_to_database()
    cursor = connection.cursor()
    update_query = "UPDATE student_courses SET ID = %s, NAME = %s,COURSE = %s,FEE = %s WHERE ID = %s"
    
    cursor.execute(update_query,(student.ID,student.NAME,student.COURSE,student.FEE,id))
    connection.commit()
    cursor.close()
    connection.close()
    return{
        "success": True,
        "message": "student updated succesfully"
    }

             # delete student
             
def delete_student(id):
    connection = get_connection_to_database()
    cursor = connection.cursor()
    delete_query = "DELETE FROM student_courses WHERE ID = %s"
    
    cursor.execute(delete_query,(id,))
    connection.commit()
    cursor.close()
    connection.close()
    return{
        "success": True,
        "message": "student deleted succesfully"
    }
