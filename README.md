# FastAPI Learning

A personal learning repository where I practice **FastAPI** and build
small API examples while learning backend development with Python.

This repository is a work in progress. I add examples, experiments, and
practice exercises as I move through different FastAPI concepts.

## Learning Topics

-   FastAPI application setup and route creation
-   HTTP methods: `GET`, `POST`, `PUT`, and `DELETE`
-   Path parameters and query parameters
-   Request bodies and Pydantic models
-   Data validation with Pydantic `Field` and `EmailStr`
-   CRUD operations using Python lists and dictionaries
-   Response models with `response_model`
-   HTTP status codes in CRUD endpoints (`201`, `204`, `404`, `409`, `422`)
-   Error handling with `HTTPException`
-   Custom exceptions and `@app.exception_handler`
-   Dependency Injection with `Depends` and `Header`

## Repository Structure

  -----------------------------------------------------------------------
  File                                Description
  ----------------------------------- -----------------------------------
  `Chapter1.py`                       FastAPI basics, route creation,
                                      multiple routes, path parameters,
                                      and path validation

  `Chapter2.py`                       Pydantic models and request-data
                                      validation, including product
                                      fields

  `Chapter3.py`                       Response models and filtering
                                      sensitive fields from API responses

  `Chapter4.py`                       HTTP status codes, `HTTPException`,
                                      custom exception handlers, and an
                                      Employee CRUD practice with status
                                      codes

  `Chapter5.py`                       Dependency Injection with `Depends`,
                                      reusable dependencies, and a
                                      header-based token check

  `Post.py`                           Practice examples for handling POST
                                      requests and request data

  `CRUD.py`                           A simple Todo API demonstrating
                                      create, read, update, and delete
                                      operations

  `Practice.py`                       Ongoing FastAPI practice, including
                                      employee models, validation, and
                                      CRUD exercises

  `FastAPI_Learning_Notes.md`         Detailed study notes covering all
                                      topics above, with examples and
                                      common mistakes
  -----------------------------------------------------------------------

> The files are independent practice examples. Run one file at a time,
> depending on the topic you want to explore.

## Requirements

-   Python 3.10 or later
-   FastAPI
-   Uvicorn
-   Pydantic
-   `email-validator` for Pydantic's `EmailStr` type

## Installation

1.  Clone this repository:

    ``` bash
    git clone https://github.com/Het3035/fastAPI.git
    ```

2.  Open the project folder:

    ``` bash
    cd fastAPI
    ```

3.  (Recommended) Create and activate a virtual environment:

    **Windows**

    ``` bash
    python -m venv venv
    venv\Scripts\activate
    ```

    **macOS / Linux**

    ``` bash
    python3 -m venv venv
    source venv/bin/activate
    ```

4.  Install the required packages:

    ``` bash
    python -m pip install fastapi "uvicorn[standard]" "pydantic[email]"
    ```

## Running an Example

Run the file you want to practise. For example:

``` bash
uvicorn Practice:app --reload
```

To run another file, replace `Practice` with its filename (without
`.py`):

``` bash
uvicorn Chapter1:app --reload
```

The development server will usually be available at:

-   API: http://127.0.0.1:8000
-   Interactive Swagger documentation: http://127.0.0.1:8000/docs
-   ReDoc documentation: http://127.0.0.1:8000/redoc

Stop the server with `Ctrl + C`.

## Example Concepts

### Path parameter

``` python
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return {"employee_id": employee_id}
```

### Pydantic request model

``` python
from pydantic import BaseModel, EmailStr, Field

class Employee(BaseModel):
    employee_id: int = Field(gt=0)
    name: str = Field(min_length=3)
    email: EmailStr
```

### Response model

A response model defines the fields returned by an endpoint. It can help
prevent sensitive fields, such as passwords, from appearing in API
responses.

``` python
class EmployeeResponse(BaseModel):
    employee_id: int
    name: str
    email: EmailStr

@app.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int):
    # Return the matching employee here
    ...
```

### Error handling with `HTTPException`

Raise `HTTPException` after the search loop so that every item is checked
first:

``` python
from fastapi import HTTPException, status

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

### Dependency Injection

A dependency is a function that FastAPI runs before the endpoint. It can
be shared by many endpoints and can block a request by raising an error:

``` python
from fastapi import Depends, Header, HTTPException

def verify_token(token: str | None = Header(default=None)):
    if token != "mysecrettoken":
        raise HTTPException(status_code=401, detail="Unauthorized")
    return {"Message": "Authorized User"}

@app.get("/secure-data")
def secure_data(user=Depends(verify_token)):
    return {"message": "Secure data accessed", "user": user}
```

## Current Learning Status

I am actively learning FastAPI and updating this repository as I
practise new concepts. Topics, examples, and code may change as my
understanding improves.

**Next learning goals:**

-   Organise endpoints using `APIRouter`
-   Practise dependency injection with databases and authentication
-   Connect FastAPI to a database
-   Learn authentication and authorization
-   Build and deploy a complete API project

## Notes

-   Current CRUD examples use in-memory Python lists for practice. Data
    is reset when the application restarts.
-   This repository is for learning and experimentation; it is not
    intended to be used as a production-ready API.
-   Some files contain separate examples or commented practice code.
    Check the selected file before running it.
-   `Chapter4.py` defines `app = FastAPI()` several times as separate
    practice sections. Uvicorn serves only the last `app` in the file, so
    comment out the other sections when testing a specific example.
-   Detailed explanations are in
    [FastAPI_Learning_Notes.md](FastAPI_Learning_Notes.md).

## Author

**Het Patel**

-   GitHub: [@Het3035](https://github.com/Het3035)
-   Repository: [FastAPI Learning](https://github.com/Het3035/fastAPI)
