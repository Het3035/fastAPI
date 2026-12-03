# FastAPI Learning Notes

## Topics Covered So Far

**Author:** Het Patel\
**Repository:**
[github.com/Het3035/fastAPI](https://github.com/Het3035/fastAPI)\
**Purpose:** Personal study notes for the FastAPI concepts learned so
far.

------------------------------------------------------------------------

# 1. What is an API?

**API (Application Programming Interface)** is a way for two software
applications to communicate with each other.

For example, a frontend application can send a request to a FastAPI
backend to retrieve employee information. The backend processes the
request and sends a response, usually in JSON format.

### Example

A frontend sends:

``` http
GET /employees/101
```

The API responds:

``` json
{
  "employee_id": 101,
  "name": "Het Patel"
}
```

------------------------------------------------------------------------

# 2. What is FastAPI?

**FastAPI** is a modern Python web framework used to build APIs. It
supports Python type hints, request validation, automatic API
documentation, and asynchronous programming.

### Main features

-   Fast API development with Python.
-   Request-data validation using Pydantic.
-   Automatic interactive documentation.
-   Support for standard HTTP methods.
-   Type hints for parameters and return values.
-   Support for asynchronous endpoints.

### Install FastAPI

``` bash
pip install fastapi
```

Install Uvicorn to run the development server:

``` bash
pip install "uvicorn[standard]"
```

### Basic FastAPI application

``` python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}
```

### Explanation

-   `FastAPI`: Imports the FastAPI class.
-   `app = FastAPI()`: Creates the application instance.
-   `@app.get("/")`: Registers a GET endpoint at the root URL.
-   `home()`: Function that runs when the endpoint is requested.
-   `return`: Sends the response to the client.

------------------------------------------------------------------------

# 3. Running a FastAPI Application

**Uvicorn** is an ASGI server that runs the FastAPI application and
handles incoming requests.

Suppose the Python file is named `main.py` and contains an object named
`app`.

Run:

``` bash
uvicorn main:app --reload
```

### Command explanation

  Part         Meaning
  ------------ ---------------------------------------
  `uvicorn`    Starts the ASGI server
  `main`       Python filename without `.py`
  `app`        FastAPI application object
  `--reload`   Restarts the server when code changes

The application normally runs at:

``` text
http://127.0.0.1:8000
```

### Automatic API documentation

FastAPI automatically provides:

-   Swagger UI: `http://127.0.0.1:8000/docs`
-   ReDoc: `http://127.0.0.1:8000/redoc`

These pages allow you to inspect and test API endpoints.

------------------------------------------------------------------------

# 4. HTTP Methods

**HTTP methods** describe the action a client wants the server to
perform on a resource.

The four main methods practised so far are:

  Method   Purpose                Example
  -------- ---------------------- -------------------------
  GET      Retrieve data          Get all employees
  POST     Create new data        Add an employee
  PUT      Update existing data   Update employee details
  DELETE   Delete data            Remove an employee

## 4.1 GET

**Definition:** GET is used to retrieve information from the server. It
should not be used to create or modify resources.

``` python
@app.get("/employees")
def get_employees():
    return {"message": "Employee list"}
```

## 4.2 POST

**Definition:** POST is used to submit data to the server, commonly to
create a new resource.

``` python
@app.post("/employees")
def create_employee():
    return {"message": "Employee created"}
```

## 4.3 PUT

**Definition:** PUT is used to update or replace an existing resource.
In a typical API, the request contains the fields needed for the
replacement or update operation.

``` python
@app.put("/employees/101")
def update_employee():
    return {"message": "Employee updated"}
```

## 4.4 DELETE

**Definition:** DELETE is used to remove a resource from the server.

``` python
@app.delete("/employees/101")
def delete_employee():
    return {"message": "Employee deleted"}
```

------------------------------------------------------------------------

# 5. Path Parameters

**Definition:** A path parameter is a variable value included directly
in the URL path. It is commonly used to identify a specific resource.

### Example URL

``` text
/employees/101
```

Here, `101` is the employee ID.

### FastAPI example

``` python
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return {
        "employee_id": employee_id
    }
```

### Explanation

-   `{employee_id}` defines a path parameter in the URL.
-   `employee_id: int` tells FastAPI to parse the value as an integer.
-   FastAPI validates the value against the declared type.

### Example requests

``` text
GET /employees/101
GET /employees/102
GET /employees/103
```

Each request passes a different value to the same endpoint.

## 5.1 Path Validation using `Path`

**Definition:** `Path` is used to add validation rules and metadata to
path parameters.

Import:

``` python
from fastapi import FastAPI, Path
```

Example:

``` python
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int = Path(gt=0)):
    return {
        "employee_id": employee_id
    }
```

### Common Path constraints

  Constraint        Meaning
  ----------------- -----------------------------
  `gt=0`            Greater than 0
  `ge=0`            Greater than or equal to 0
  `lt=100`          Less than 100
  `le=100`          Less than or equal to 100
  `min_length=3`    Minimum string length of 3
  `max_length=20`   Maximum string length of 20

Example:

``` python
@app.get("/products/{product_id}")
def get_product(product_id: int = Path(gt=0)):
    return {"product_id": product_id}
```

A product ID of `0` or a negative value fails validation.

------------------------------------------------------------------------

# 6. Query Parameters

**Definition:** Query parameters are optional or required values passed
after `?` in a URL. They are commonly used for filtering, searching,
sorting, and pagination.

### Example URL

``` text
/employees?department=IT&salary=25000
```

Here:

- `department=IT`
- `salary=25000`

### FastAPI example

``` python
from fastapi import FastAPI, Query

app = FastAPI()

@app.get("/employees")
def get_employees(
    department: str,
    salary: int
):
    return {
        "department": department,
        "salary": salary
    }
```

### Optional query parameters

Use a union with `None` and set the default to `None`.

``` python
@app.get("/employees")
def get_employees(
    department: str | None = None
):
    return {
        "department": department
    }
```

If the query parameter is not supplied, its value is `None`.

### Query validation

``` python
@app.get("/employees")
def get_employees(
    department: str | None = Query(default=None, max_length=20),
    salary: float | None = Query(default=None, ge=1000, le=100000),
    experience: int | None = Query(default=None, ge=0)
):
    return {
        "department": department,
        "salary": salary,
        "experience": experience
    }
```

### Common Query constraints

  Constraint        Meaning
  ----------------- ----------------------------
  `gt=0`            Greater than 0
  `ge=0`            Greater than or equal to 0
  `lt=100`          Less than 100
  `le=100`          Less than or equal to 100
  `min_length=3`    Minimum string length
  `max_length=20`   Maximum string length

### Path parameter vs Query parameter

  Path parameter                   Query parameter
  -------------------------------- -----------------------------------
  Part of the URL path             Appears after `?`
  Commonly identifies a resource   Commonly filters or searches data
  `/employees/101`                 `/employees?department=IT`

------------------------------------------------------------------------

# 7. Pydantic

**Definition:** Pydantic is a Python library used for data parsing and
validation. FastAPI uses Pydantic models to validate request bodies and
define structured data.

Install:

``` bash
pip install pydantic
```

## 7.1 BaseModel

**Definition:** `BaseModel` is the base class used to define Pydantic
models. It describes the expected fields and their data types.

Example:

``` python
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    city: str
```

The model expects:

- `name` as a string.
- `age` as an integer.
- `city` as a string.

## 7.2 Using a Pydantic model in POST

``` python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int
    city: str

@app.post("/students")
def create_student(student: Student):
    return {
        "message": "Student created successfully",
        "data": student
    }
```

### Example request body

``` json
{
  "name": "Het Patel",
  "age": 21,
  "city": "Ahmedabad"
}
```

FastAPI reads the JSON request body and validates it using the `Student`
model.

------------------------------------------------------------------------

# 8. Pydantic Field Validation

**Definition:** `Field` is used to define additional validation rules
and metadata for fields inside a Pydantic model.

Import:

``` python
from pydantic import BaseModel, Field
```

Example:

``` python
class Employee(BaseModel):
    employee_id: int = Field(gt=0)
    name: str = Field(min_length=3)
    age: int = Field(ge=18, le=60)
    salary: float = Field(ge=5000)
```

### Explanation

  Field           Validation       Meaning
  --------------- ---------------- ------------------------------
  `employee_id`   `gt=0`           Must be greater than 0
  `name`          `min_length=3`   At least 3 characters
  `age`           `ge=18, le=60`   Between 18 and 60, inclusive
  `salary`        `ge=5000`        At least 5000

### Common Field constraints

  Constraint     Meaning
  -------------- --------------------------
  `gt`           Greater than
  `ge`           Greater than or equal to
  `lt`           Less than
  `le`           Less than or equal to
  `min_length`   Minimum string length
  `max_length`   Maximum string length
  `default`      Default value

------------------------------------------------------------------------

# 9. EmailStr

**Definition:** `EmailStr` is a Pydantic type used to validate email
address values.

Example:

``` python
from pydantic import BaseModel, EmailStr

class Employee(BaseModel):
    name: str
    email: EmailStr
```

Valid example:

``` json
{
  "name": "Het Patel",
  "email": "het@gmail.com"
}
```

An invalid email format will fail validation.

### Installation requirement

`EmailStr` requires the email validation dependency:

``` bash
pip install "pydantic[email]"
```

------------------------------------------------------------------------

# 10. `model_dump()`

**Definition:** `model_dump()` is a Pydantic method that converts a
Pydantic model instance into a standard Python dictionary.

Example:

``` python
from pydantic import BaseModel

class Employee(BaseModel):
    employee_id: int
    name: str

employee = Employee(
    employee_id=101,
    name="Het Patel"
)

employee_data = employee.model_dump()

print(employee_data)
```

Output:

``` python
{
    "employee_id": 101,
    "name": "Het Patel"
}
```

### Why is it useful?

It is useful when you want to store Pydantic model data in a Python list
or dictionary, or pass it to code that expects standard Python data
structures.

**Important:** If you store `employee.model_dump()` in a list, each item
is a dictionary. Access its values using dictionary syntax:

``` python
employee["employee_id"]
```

Do not use:

``` python
employee.employee_id
```

That attribute syntax applies to a Pydantic model instance, not a
dictionary.

------------------------------------------------------------------------

# 11. Python Lists and Dictionaries in CRUD APIs

In early practice, a Python list can be used as temporary storage for
API data.

## 11.1 List of dictionaries

Example:

``` python
Employees = [
    {
        "employee_id": 101,
        "name": "Het Patel",
        "department": "IT"
    },
    {
        "employee_id": 102,
        "name": "Rahul Shah",
        "department": "HR"
    }
]
```

-   `Employees` is a list.
-   Each employee is a dictionary.
-   Each dictionary stores key-value pairs.

### Accessing employee data

``` python
for employee in Employees:
    print(employee["name"])
```

## 11.2 `enumerate()`

**Definition:** `enumerate()` is a Python function that provides both
the index and the value while looping over an iterable.

Example:

``` python
for index, employee in enumerate(Employees):
    print(index, employee)
```

It is useful when you need to update or delete an item by its position
in a list.

## 11.3 `append()`

**Definition:** `append()` adds an item to the end of a list.

``` python
Employees.append({
    "employee_id": 103,
    "name": "Priya Patel"
})
```

## 11.4 `pop()`

**Definition:** `pop()` removes an item from a list using its index and
returns the removed item.

``` python
Employees.pop(0)
```

This removes the first item.

## 11.5 `update()`

**Definition:** The dictionary `update()` method adds key-value pairs or
changes existing values in a dictionary.

``` python
employee = {
    "employee_id": 101,
    "name": "Het Patel",
    "salary": 25000
}

employee.update({
    "salary": 30000
})
```

The employee's salary is now `30000`, while the other fields remain
unchanged.

------------------------------------------------------------------------

# 12. CRUD Operations

**Definition:** CRUD stands for Create, Read, Update, and Delete. These
are the four basic operations used to manage data in an application.

  Operation   HTTP method   Purpose
  ----------- ------------- ---------------------------
  Create      POST          Add a new record
  Read        GET           Retrieve records
  Update      PUT           Update an existing record
  Delete      DELETE        Remove a record

## 12.1 Create -- POST

``` python
Employees = []

@app.post("/employees")
def create_employee(employee: Employee):
    Employees.append(employee.model_dump())

    return {
        "message": "Employee created successfully",
        "data": employee
    }
```

Explanation:

1. FastAPI receives employee data.
2. Pydantic validates the request.
3. `model_dump()` converts the model into a dictionary.
4. `append()` stores the dictionary in the list.

## 12.2 Read all -- GET

``` python
@app.get("/employees")
def get_employees():
    return Employees
```

This returns all employees stored in the list.

## 12.3 Read one -- GET by ID

``` python
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    for employee in Employees:
        if employee["employee_id"] == employee_id:
            return employee

    return {"error": "Employee not found"}
```

This searches for an employee using the employee ID.

**Note:** This simple error dictionary is suitable for understanding the
search logic, but it does not set an HTTP 404 status code. Proper error
handling with `HTTPException` is covered in Section 15.

## 12.4 Update -- PUT

A separate model can describe which fields are allowed to change.

``` python
class EmployeeUpdate(BaseModel):
    salary: float = Field(ge=5000)
    department: str
```

Example endpoint:

``` python
@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, update_employee: EmployeeUpdate):
    for employee in Employees:
        if employee["employee_id"] == employee_id:
            employee.update(update_employee.model_dump())

            return {
                "message": "Employee updated successfully",
                "data": employee
            }

    return {"error": "Employee not found"}
```

Explanation:

1. Receive the employee ID from the URL.
2. Receive the new salary and department in the request body.
3. Search the list for the employee.
4. Update only the supplied fields.
5. Return the updated employee.

## 12.5 Delete -- DELETE

``` python
@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    for index, employee in enumerate(Employees):
        if employee["employee_id"] == employee_id:
            Employees.pop(index)

            return {
                "message": "Employee deleted successfully"
            }

    return {"error": "Employee not found"}
```

Explanation:

1. Loop through the employees using `enumerate()`.
2. Compare the employee ID.
3. If it matches, remove the employee using `pop(index)`.
4. Return a success message.

### Important limitation of list-based storage

The list is stored in application memory. It is not a permanent
database. Data is normally lost when the application restarts, and it is
not suitable for production data storage.

------------------------------------------------------------------------

# 13. Response Models (`response_model`)

**Definition:** A response model defines and validates the structure of
the data an API endpoint sends back to the client.

It can also filter out fields that should not be included in the
response.

### Example

Suppose an employee record contains a password. We do not want to expose
that password through the API.

Define the full model:

``` python
class Employee(BaseModel):
    employee_id: int
    name: str
    age: int
    email: EmailStr
    salary: float
    department: str
    password: str
```

Define a response model without the password:

``` python
class EmployeeResponse(BaseModel):
    employee_id: int
    name: str
    age: int
    email: EmailStr
    salary: float
    department: str
```

Use it in an endpoint:

``` python
@app.get(
    "/employees/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee(employee_id: int):
    return {
        "employee_id": 101,
        "name": "Het Patel",
        "age": 21,
        "email": "het@gmail.com",
        "salary": 25000,
        "department": "IT",
        "password": "het123"
    }
```

### API response

``` json
{
  "employee_id": 101,
  "name": "Het Patel",
  "age": 21,
  "email": "het@gmail.com",
  "salary": 25000,
  "department": "IT"
}
```

The password is excluded from the response because it is not part of
`EmployeeResponse`.

### Important points

-   The returned data must match the response model.
-   FastAPI validates the response against the model.
-   Fields not included in the response model are normally filtered out.
-   If required fields are missing or have incompatible values, FastAPI
    can raise a `ResponseValidationError`.

**Remember:** `response_model` does not search for data in a list. You
must write the search logic yourself and return the matching employee.

------------------------------------------------------------------------

# 14. HTTP Status Codes

**Definition:** HTTP status codes are three-digit numbers returned by a
server to describe the result of an HTTP request.

They are grouped into categories:

  Category   Meaning
  ---------- --------------------
  2xx        Successful request
  3xx        Redirection
  4xx        Client-side error
  5xx        Server-side error

The most important status codes for beginner REST API development are:

  -----------------------------------------------------------------------------
  Code              Name              Meaning           Common use
  ----------------- ----------------- ----------------- -----------------------
  200               OK                Request           Successful GET or PUT
                                      successful        

  201               Created           Resource created  Successful POST

  204               No Content        Successful, no    Successful DELETE
                                      response body     

  400               Bad Request       Request is        Invalid request
                                      invalid           

  401               Unauthorized      Authentication is Login/token problem
                                      missing or        
                                      invalid           

  403               Forbidden         User is not       Permission denied
                                      allowed to access 
                                      the resource      

  404               Not Found         Requested         Employee not found
                                      resource does not 
                                      exist             

  405               Method Not        HTTP method is    Unsupported method
                    Allowed           not supported for 
                                      the route         

  409               Conflict          Request conflicts Duplicate/conflicting
                                      with the current  data
                                      resource state    

  422               Unprocessable     Request data      Invalid Pydantic input
                    Content           failed validation 

  429               Too Many Requests Client sent too   Rate limiting
                                      many requests     

  500               Internal Server   Unexpected        Unhandled application
                    Error             server-side error error

  502               Bad Gateway       Gateway received  Proxy/upstream issue
                                      an invalid        
                                      upstream response 

  503               Service           Server is         Maintenance/overload
                    Unavailable       temporarily       
                                      unavailable       

  504               Gateway Timeout   Gateway did not   Upstream timeout
                                      receive an        
                                      upstream response 
                                      in time           
  -----------------------------------------------------------------------------

## 14.1 Using status codes in FastAPI

Import `status`:

``` python
from fastapi import FastAPI, status
```

### POST -- 201 Created

``` python
@app.post(
    "/employees",
    status_code=status.HTTP_201_CREATED
)
def create_employee():
    return {
        "message": "Employee created successfully"
    }
```

### GET -- 200 OK

``` python
@app.get(
    "/employees",
    status_code=status.HTTP_200_OK
)
def get_employees():
    return Employees
```

### DELETE -- 204 No Content

``` python
@app.delete(
    "/employees/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_employee(employee_id: int):
    # Add delete logic here
    return None
```

For a 204 response, the server must not send a response body.

### Important: Automatic validation status

FastAPI normally returns **422 Unprocessable Content** when request data
fails validation, such as when a required field is missing or a value
violates a Pydantic constraint.

You do not need to manually set 422 for normal request validation.

------------------------------------------------------------------------

# 15. Error Handling with `HTTPException`

**Definition:** `HTTPException` is a FastAPI exception used to stop the
request and return an HTTP error response with a status code and a
message.

Import:

``` python
from fastapi import FastAPI, HTTPException, status
```

### Why not return an error dictionary?

Returning `{"error": "Employee not found"}` sends a normal **200 OK**
response, so the client cannot tell that something went wrong. It also
breaks endpoints that use `response_model`. Raising `HTTPException` sends
the correct status code and skips the normal return value.

## 15.1 Raising a 404 error

``` python
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    for employee in Employees:
        if employee["employee_id"] == employee_id:
            return employee

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Employee not found"
    )
```

Response for an ID that does not exist (status `404 Not Found`):

``` json
{
  "detail": "Employee not found"
}
```

### Explanation

-   `status_code`: The HTTP status code sent to the client.
-   `detail`: The message sent in the `detail` field of the JSON body.
-   `raise` stops the function immediately, so nothing after it runs.
-   Place the `raise` **after** the loop, so every employee is checked
    first (see Mistake 7).

## 15.2 Status codes in a complete CRUD API

``` python
@app.post("/employees", status_code=status.HTTP_201_CREATED)
def create_employee(employee: Employee):
    for existing in Employees:
        if existing["employee_id"] == employee.employee_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Employee ID already exists"
            )

    Employees.append(employee.model_dump())
    return {"message": "Employee created successfully", "employee": employee}


@app.delete(
    "/employees/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_employee(employee_id: int):
    for index, employee in enumerate(Employees):
        if employee["employee_id"] == employee_id:
            Employees.pop(index)
            return None

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Employee not found"
    )
```

| Operation              | Success                | Failure                           |
|------------------------|------------------------|-----------------------------------|
| POST (create)          | 201 Created            | 409 Conflict (duplicate ID)       |
| GET (read one)         | 200 OK                 | 404 Not Found                     |
| PUT (update)           | 200 OK                 | 404 Not Found                     |
| DELETE                 | 204 No Content         | 404 Not Found                     |
| Any (invalid body)     | -                      | 422 (automatic, from Pydantic)    |

**Note:** A `204` response has no body. If the delete endpoint returns
`None` without a `404` check, deleting an ID that does not exist still
returns `204`, which wrongly looks like a success.

## 15.3 Custom exceptions and `exception_handler`

**Definition:** An exception handler lets you control the response sent
when a specific exception is raised anywhere in the application. It is
useful for returning one consistent error format.

``` python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()


class UserNotFoundException(Exception):
    def __init__(self, name: str):
        self.name = name


@app.exception_handler(UserNotFoundException)
def user_not_found_handler(request: Request, exc: UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            "status": "error",
            "message": f"user {exc.name} not found"
        }
    )


@app.get("/user/{name}")
def get_user(name: str):
    if name != "Het":
        raise UserNotFoundException(name)
    return {"name": name}
```

Request `GET /user/Rahul` returns status `404` with:

``` json
{
  "status": "error",
  "message": "user Rahul not found"
}
```

### Explanation

1.  `UserNotFoundException` is a custom Python exception that stores the
    name that was not found.
2.  `@app.exception_handler(...)` registers a function that runs whenever
    that exception is raised.
3.  The handler receives the `Request` and the exception (`exc`) and
    returns a `JSONResponse` with the status code and body you choose.
4.  The endpoint only has to `raise UserNotFoundException(name)`.

### `HTTPException` vs custom exception handler

| `HTTPException`                         | Custom exception handler                       |
|-----------------------------------------|------------------------------------------------|
| Quick, defined where the error happens  | Defined once, reused across many endpoints     |
| Body is always `{"detail": ...}`        | You decide the whole response body             |
| Best for simple errors                   | Best for a consistent error format             |

------------------------------------------------------------------------

# 16. Common Mistakes and Their Solutions

## Mistake 1: Using attribute access on a dictionary

Incorrect:

``` python
employee.employee_id
```

Correct when `employee` is a dictionary:

``` python
employee["employee_id"]
```

## Mistake 2: Forgetting `enumerate()`

Incorrect:

``` python
for index, employee in Employees:
    ...
```

Correct:

``` python
for index, employee in enumerate(Employees):
    ...
```

## Mistake 3: Updating the entire employee with incomplete data

This can remove existing employee fields:

``` python
Employees[index] = update_employee.model_dump()
```

If the update model contains only salary and department, the other
fields will be lost.

To update selected fields in the existing dictionary:

``` python
Employees[index].update(update_employee.model_dump())
```

## Mistake 4: Incorrect dictionary syntax

Incorrect:

``` python
return {
    {
        "name": "Het"
    }
}
```

Correct:

``` python
return {
    "name": "Het"
}
```

A dictionary cannot be placed inside a set because dictionaries are
unhashable.

## Mistake 5: Returning the wrong response structure

If the response model expects one employee:

``` python
response_model=EmployeeResponse
```

Return one employee dictionary, not a wrapper containing a list of
employees.

## Mistake 6: Returning an error dictionary with a response model

If an endpoint declares:

``` python
response_model=EmployeeResponse
```

but returns:

``` python
{"error": "Employee not found"}
```

the response does not match the required employee fields. FastAPI can
raise a response validation error.

Use `HTTPException` instead (see Section 15).

## Mistake 7: Putting `raise HTTPException` inside the loop

Incorrect:

``` python
for employee in Employees:
    if employee["employee_id"] == employee_id:
        return employee
    raise HTTPException(status_code=404, detail="Employee not found")
```

The `raise` runs on the **first** employee that does not match, so only
the first item in the list can ever be found. Looking up employee `102`
returns `404` even though it exists.

Correct: raise after the loop has checked every item.

``` python
for employee in Employees:
    if employee["employee_id"] == employee_id:
        return employee

raise HTTPException(status_code=404, detail="Employee not found")
```

## Mistake 8: DELETE returns 204 even when nothing was deleted

If the delete loop finds no match and the function ends, FastAPI returns
the `204` set in the decorator. Always finish with a
`raise HTTPException(status_code=404, ...)`.

## Mistake 9: Path variable name does not match the function parameter

Incorrect:

``` python
@app.get("/users/{users_id}")
def get_user(user_id: int):
    ...
```

The names `users_id` and `user_id` differ, so FastAPI treats `user_id` as
a required **query** parameter. A request to `/users/5` fails with a
`422` error (`Field required`). Use the same name in both places.

## Mistake 10: Several `app = FastAPI()` in one file

``` python
app = FastAPI()
# ... routes ...

app = FastAPI()   # replaces the first app
```

`uvicorn file:app` serves only the **last** `app`. Routes registered on
an earlier `app` object are lost. Use one `app` per file, or separate
files for separate practice examples.

------------------------------------------------------------------------

# 17. Topics Covered -- Quick Revision

    No. Topic                    What to remember
  ----- ------------------------ ---------------------------------------------
      1 API                      Communication between applications
      2 FastAPI                  Python framework for building APIs
      3 Uvicorn                  ASGI server used to run the application
      4 HTTP methods             GET, POST, PUT, DELETE
      5 Path parameters          Values inside the URL path
      6 Path validation          Use `Path()`
      7 Query parameters         Values after `?` in the URL
      8 Query validation         Use `Query()`
      9 Pydantic                 Data validation library
     10 BaseModel                Defines structured data models
     11 Field                    Adds field validation rules
     12 EmailStr                 Validates email address format
     13 model_dump()             Converts a Pydantic model into a dictionary
     14 Lists and dictionaries   Temporary in-memory data storage
     15 CRUD                     Create, Read, Update, Delete
     16 enumerate()              Gets index and item during iteration
     17 Response model           Validates and filters API responses
     18 HTTP status codes        Describes the result of an HTTP request
     19 HTTPException            Returns a real HTTP error such as 404
     20 exception_handler        Custom response for a custom exception
     21 Custom exception         Your own exception class for app errors

------------------------------------------------------------------------

# 18. Recommended Next Topics

These are learning goals, not topics covered in these notes yet.

1.  Organising APIs using `APIRouter`.
2.  Dependency Injection using `Depends`.
3.  Middleware.
4.  Database integration with SQLite and PostgreSQL.
5.  SQLAlchemy and ORM concepts.
6.  Authentication and JWT.
7.  Password hashing.
8.  Async and await.
9.  File uploads.
10. CORS.
11. Environment variables and configuration.
12. Deployment.

------------------------------------------------------------------------

## Final Note

These notes cover the FastAPI topics practised so far. The employee
examples use simple in-memory data to make the fundamentals easier to
understand. As you progress, you will replace this temporary storage
with a real database and learn authentication, databases,
and deployment.

**Keep practising each concept by writing the code yourself rather than
only reading the examples.**
