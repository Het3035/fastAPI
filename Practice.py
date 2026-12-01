# Task 1 — Student Marks API
# Create a FastAPI endpoint with the following requirements:
# - Endpoint: GET /students/{student_id}/marks/{marks}
# - student_id must be an integer greater than 0.
# - marks must be between 0 and 100 (inclusive).
# - Add an optional query parameter subject (string).
# - If the subject isn't provided, it should return null (or None in Python)


# from fastapi import FastAPI,Path,Query

# app=FastAPI()

# @app.get('/students/{student_id}/marks/{marks}')
# def get_details(student_id:int=Path(gt=0),marks:float=Path(le=100,ge=0),subject:str|None= Query(default=None)):
#     return(
#         {
#             'Student ID':student_id,
#             'Marks':marks,
#             'subject':subject
#         }
#     )



# Task 2 — Product Filtering API
# Difficulty: Intermediate
# Create an endpoint for filtering products.
# Requirements
# - Endpoint: GET /products/{product_id}
# - product_id must be greater than 0.
# - category is an optional query parameter.
# - price is an optional query parameter.
# - If price is provided, it must be greater than 0.
# - Return all three values in JSON.


# from fastapi import FastAPI,Path,Query


# app=FastAPI()

# @app.get('/products/{product_id}')
# def get_details(product_id:int=Path(gt=0),category:str|None=Query(default=None),price:float|None=Query(default=0,gt=0)):        
#     return {
#         'Product ID':product_id,
#         'Category':category,
#         'Price':price
#     }



# Create an endpoint:

# GET /employees/{employee_id}

# Requirements:
# - employee_id: integer, greater than 0.
# - department: optional string query parameter, maximum 20 characters.
# - salary: optional float query parameter, minimum 1000 and maximum 100000.
# - experience: optional integer query parameter, minimum 0.
# - Return all four values as JSON.

# from fastapi import FastAPI,Path,Query

# app=FastAPI()

# @app.get('/employees/{employee_id}')
# def get_details(employee_id:int=Path(gt=0),department:str|None=Query(default=None,max_length=20),salary:float|None=Query(default=None,ge=1000,le=100000),experience:int|None=Query(default=None,ge=0)):
#     return{
#         'Employee ID':employee_id,
#         'Department':department,
#         'Salary':salary,
#         'Experience':experience
#     }




# from fastapi import FastAPI,Path,Query

# app=FastAPI()

# @app.get('/orders/{order_id}')
# def order_track(order_id:int=Path(gt=0),status:str|None=Query(default=None,max_length=15),amount:float|None=Query(default=None,min=100,max=50000),quantity:int|None=Query(default=None,min=1,max=50)):
#     return {
#         'Order Message':'Order Found',
#         'Order ID':order_id,
#         'Status':status,
#         'Amount':amount,
#         'Quantity':quantity
#     }


# Student Management API

# Requirements

# Add students.
# Get all students.
# Get a student by ID.
# Update student details.
# Delete a student.
# Use Pydantic validation.

from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

students=[]
class Student(BaseModel):
    id:int
    name:str
    division:str

@app.post('/students')
def create_student(student:Student):
    students.append(student)
    return{
    'message':'Student Created Successfully',
    'data':student
}

@app.get('/students')
def get_students():
    return students

@app.get('/students/{student_id}')
def get_student(student_id:int):
    for student in students:
        if student.id==student_id:
            return student
    return{
        'error':'Error to Find Student'
    }

@app.put('/students/{student_id}')
def update_student(student_id:int,updateStudent:Student):
    for index,student in students:
        if student.id==student_id:
            students[index]=updateStudent
            return{
                'message':'Student Updated Succuessfully',
                'data':updateStudent
            }
    return{
        'error':'Error to Update Student'
    }

@app.delete('/students/{student_id}')
def delete_student(student_id:int):
    for index,student in students:
        if student.id==student_id:
            students.pop(index)
            return{
                'message':'Student Deleted Successfully'
                
            }
    return{
        'error':'Error to Delete Student'
    }