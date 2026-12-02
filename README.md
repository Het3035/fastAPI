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
-   HTTP status codes and basic error handling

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

  `Chapter4.py`                       HTTP status codes and introductory
                                      error-handling examples

  `Post.py`                           Practice examples for handling POST
                                      requests and request data

  `CRUD.py`                           A simple Todo API demonstrating
                                      create, read, update, and delete
                                      operations

  `Practice.py`                       Ongoing FastAPI practice, including
                                      employee models, validation, and
                                      CRUD exercises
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

## Current Learning Status

I am actively learning FastAPI and updating this repository as I
practise new concepts. Topics, examples, and code may change as my
understanding improves.

**Next learning goals:** - Practise status codes and exception
handling - Organise endpoints using `APIRouter` - Learn dependency
injection - Connect FastAPI to a database - Learn authentication and
authorization - Build and deploy a complete API project

## Notes

-   Current CRUD examples use in-memory Python lists for practice. Data
    is reset when the application restarts.
-   This repository is for learning and experimentation; it is not
    intended to be used as a production-ready API.
-   Some files contain separate examples or commented practice code.
    Check the selected file before running it.

## Author

**Het Patel**

-   GitHub: [@Het3035](https://github.com/Het3035)
-   Repository: [FastAPI Learning](https://github.com/Het3035/fastAPI)
