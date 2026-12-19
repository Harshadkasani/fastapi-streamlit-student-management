from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
import student_repo

               #  get all students from DB with GET method

app = FastAPI()
base_path = "/api"
@app.get(f'{base_path}/students')
def get_all_students():
    return student_repo.get_students()

         # get individual student based on ID with GET method

@app.get(f'{base_path}/students/{{student_ID}}')
def get_student_by_ID(student_ID:int):
    return student_repo.get_student_byID(student_ID)

               # insert new student in DB with POST method

class Student(BaseModel):
    ID : int = Field(...,ge=1,le=999)
    NAME : str = Field(...,min_length=3,max_length=15)
    COURSE : str = Field(...,min_length=3,max_length=15)
    FEE : int = Field(...,gt=0)

@app.post(f'{base_path}/student',status_code=201)
def create_student(student:Student):
    return student_repo.insert_student(student)

                 # update details already existing student details in DB using PUT method

@app.put(f"{base_path}/student/{{student_id}}/update")
def update_student(student_id:int,student:Student):
    return student_repo.update_student(student_id,student)

     # delete existing student record in DB by using DELETE method

@app.delete(f"{base_path}/student/{{student_id}}/delete")
def update_student(student_id:int):
    return student_repo.delete_student(student_id)
