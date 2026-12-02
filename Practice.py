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

# from fastapi import FastAPI
# from pydantic import BaseModel

# app=FastAPI()

# students=[]
# class Student(BaseModel):
#     id:int
#     name:str
#     division:str

# @app.post('/students')
# def create_student(student:Student):
#     students.append(student)
#     return{
#     'message':'Student Created Successfully',
#     'data':student
# }

# @app.get('/students')
# def get_students():
#     return students

# @app.get('/students/{student_id}')
# def get_student(student_id:int):
#     for student in students:
#         if student.id==student_id:
#             return student
#     return{
#         'error':'Error to Find Student'
#     }

# @app.put('/students/{student_id}')
# def update_student(student_id:int,updateStudent:Student):
#     for index,student in students:
#         if student.id==student_id:
#             students[index]=updateStudent
#             return{
#                 'message':'Student Updated Succuessfully',
#                 'data':updateStudent
#             }
#     return{
#         'error':'Error to Update Student'
#     }

# @app.delete('/students/{student_id}')
# def delete_student(student_id:int):
#     for index,student in students:
#         if student.id==student_id:
#             students.pop(index)
#             return{
#                 'message':'Student Deleted Successfully'
                
#             }
#     return{
#         'error':'Error to Delete Student'
#     }








# Employee Management API

# Requirements:
# 1. Create a GET endpoint: /employees/{employee_id}.
# 2. employee_id must be an integer greater than 0.
# 3. Add an optional query parameter department (maximum 20 characters).
# 4. Add an optional query parameter salary (minimum 1000 and maximum 100000).
# 5. Add an optional query parameter experience (minimum 0).
# 6. Return all received values in a dictionary.


# from fastapi import FastAPI,Path,Query
# from pydantic import BaseModel

# app=FastAPI()

# @app.get('/employees/{employee_id}')
# def get_employee(employee_id:int=Path(gt=0),department:str|None=Query(default=None,max_length=20),salary:int|None=Query(default=None,ge=1000,le=100000),experience:int|None=Query(default=None,ge=0)):
#     return{
#         'employeeID':employee_id,
#         'Department':department,
#         'Salary':salary,
#         'Experience':experience
#     }







# Student Search API
# Scenario: Create an API to search and filter students.

# Parameter	Type	Validation / Default
# name	str	Optional, default None
# age	int	Default 18, minimum 5
# city	str	Default "Ahmedabad"
# marks	float	Default 0, range 0–100
# is_active	bool	Default True

# from fastapi import FastAPI,Query
# from pydantic import BaseModel

# app=FastAPI()

# @app.get('/students')
# def get_students(name:str|None=Query(default=None),age:int=Query(default=18,ge=5),city:str=Query(default='Ahmedabad'),marks:float=Query(default=0,ge=0,le=100),is_active:bool=Query(default=True)):
#     return{
#         'Name':name,
#         'Age':age,
#         'City':city,
#         'Marks':marks,
#         'is_active':is_active
#     }







# Student Registration API
# Scenario: Create an API for student registration.

# Requirements
# 1. Create a POST endpoint: /students.
# 2. Create a Pydantic model named Student.
# 3. Accept these fields:


# from fastapi import FastAPI
# from pydantic import BaseModel,EmailStr,Field

# app=FastAPI()

# class Student(BaseModel):
#     name:str
#     age:int
#     email:EmailStr
#     city:str
#     marks:float

# Students=[]
# @app.post('/students')
# def create_student(student:Student):
#     Students.append(student)
#     return{
#         'message':'Student Created Successfully',
#         'data':student
#     }






# Employee Registration with Validation
# POST + Pydantic
# Intermediate

# Scenario: Build an Employee Registration API.
# Requirements
# Create a Pydantic model named Employee.
# Field	Validation
# employee_id	Integer, greater than 0
# name	String, minimum 3 characters
# email	Valid email
# age	Integer, 18–60
# salary	Float, minimum 5000
# department	String

# from fastapi import FastAPI
# from pydantic import BaseModel,EmailStr,Field

# app=FastAPI()

# Employees=[]
# class Employee(BaseModel):
#     employee_id:int=Field(gt=0)
#     name:str=Field(min_length=3)
#     age:int=Field(ge=18,le=60)
#     email:EmailStr
#     salary:float=Field(ge=5000)
#     department:str

# @app.post('/employees')
# def create_employee(employee:Employee):
#     Employees.append(employee)
#     return{
#         'message':'Employee Created Successfully',
#         'data':employee
#     }









# Employee Management API (GET + POST)
# Intermediate
#  List + Filtering


# Now let's build on your previous question.

# Scenario: You have registered multiple employees. Now you need to retrieve all employees and search for a particular employee.
# Requirements
# Use your previous Employee Pydantic model.

# Create two endpoints:

# 1. POST /employees
# - Register a new employee.
# - Store employee details in the Employees list.
# - Return a success message.
# 2. GET /employees
# - Return all registered employees.
# - If the list is empty, return an appropriate message.
# 3. GET /employees/{employee_id}
# - Search employee using employee ID.
# - If found, return employee details.
# - If not found, return "Employee Not Found".


# from fastapi import FastAPI
# from pydantic import BaseModel,EmailStr,Field

# app=FastAPI()

# Employees=[]

# class Employee(BaseModel):
#     employee_id:int=Field(gt=0)
#     name:str=Field(min_length=3)
#     age:int=Field(ge=18,le=60)
#     email:EmailStr
#     salary:float=Field(ge=5000)
#     department:str
    
# @app.post('/employees')
# def create_employee(employee:Employee):
#     Employees.append(employee.model_dump())
#     return{
#         'message':'Employee Created Succeessfully',
#         'data':employee
#     }

# @app.get('/employees')
# def get_employees():
#     return Employees

# @app.get('/employees/{employee_id}')
# def get_employee(employee_id:int):
#     for employee in Employees:
#         if employee.employee_id==employee_id:
#             return employee
#     return{
#         'error':'Error to Found Employee'
#     }
        
# @app.put('/employee/{employee_id}')
# def update_employee(employee_id:int,updateEmployee:Employee):
#     for index,employee in enumerate(Employees):
#         if employee.employee_id==employee_id:
#             Employees[index]=updateEmployee
#             return{
#                 'Message':'Employee Updated Successfully'
#             }
#     return{
#         'Error':'Error to Update Employee'
#     }

# @app.delete('/employee/{employee_id}')
# def delete_employee(employee_id:int):
#     for index,employee in enumerate(Employees):
#         if employee['employee_id']==employee_id:
#             Employees.pop(index)
#             return{
#                 'message':'Employee Deleted Successfully'
#             }
#     return{
#         'Error':'Error to Delete Employee'
#     }
    






# Create an Employee Response Model
# Suppose your employee data contains:
# - employee_id
# - name
# - age
# - email
# - salary
# - department
# - password
# But you don't want to send the password to the client.

# Your task:
# 1. Create an EmployeeResponse model using BaseModel.
# 2. Include all fields except password.
# 3. Create a GET endpoint /employees/{employee_id}.
# 4. Use response_model=EmployeeResponse in the endpoint.


from fastapi import FastAPI
from pydantic import BaseModel,EmailStr,Field

app=FastAPI()

Employees = [
    {
        "employee_id": 101,
        "name": "Het Patel",
        "age": 21,
        "email": "het@gmail.com",
        "salary": 25000,
        "department": "IT",
        "password": "het123"
    },
    {
        "employee_id": 102,
        "name": "Rahul Shah",
        "age": 24,
        "email": "rahul@gmail.com",
        "salary": 35000,
        "department": "HR",
        "password": "rahul456"
    },
    {
        "employee_id": 103,
        "name": "Priya Patel",
        "age": 23,
        "email": "priya@gmail.com",
        "salary": 30000,
        "department": "Finance",
        "password": "priya789"
    }
]

class Employee(BaseModel):
    employee_id:int
    name:str
    age:int
    email:EmailStr
    salary:float
    department:str
    password:str

class EmployeeResponse(BaseModel):
    employee_id:int
    name:str
    age:int
    email:EmailStr
    salary:float
    department:str

@app.get('/employees/{employee_id}', response_model=EmployeeResponse)
def get_employee(employee_id: int):
    for employee in Employees:
        if employee["employee_id"] == employee_id:
            return employee

    return {"error": "Employee Not Found"}