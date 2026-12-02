##########################################################
#
#                Status Codes / Error Handling           #
#
##########################################################


'''
    HTTP Status Code Represnt the Status/Result of Data

    For Ex: if you get Status Code 201 then it means User/Data Created Successfully.
                                   404 then it means User/Data Not Found. 
            Status Code Help to identify Errors.

'''
# Code	Name	                Meaning
# 200	OK	                 Request successful
# 201	Created	             New data created successfully
# 204	No Content	         Successful request, no response body
# 400	Bad Request	         Invalid request
# 401	Unauthorized	     Authentication required or invalid
# 403	Forbidden	         Access denied
# 404	Not Found	         Requested data not found
# 405	Method Not Allowed	 HTTP method not supported
# 409	Conflict	         Duplicate or conflicting data
# 422	Unprocessable Content Validation error
# 429	Too Many Requests	  Too many API requests
# 500	Internal Server Error Unexpected server error
# 502	Bad Gateway	          Invalid upstream server response
# 503	Service Unavailable	  Server temporarily unavailable
# 504	Gateway Timeout	      Server response timeout

from fastapi import FastAPI,status,HTTPException
from pydantic import BaseModel

app=FastAPI()

@app.post('/create_user',status_code=status.HTTP_201_CREATED)
def create_user():
    return{
        'Message':'User Created Successfully'
    }

@app.get('/user')
def get_users():
    return{
        'Status':'Success',
        'Message':'User Fetched',
        'Data':{
        'Name':'Het',
        'Age':19
        }
    }

@app.get('/users/{users_id}')
def get_user(user_id:int):
    if user_id!=1:
        raise HTTPException(
            status_code=404,
            detail='User not Found'
        )
    return{
        "id":1,
        "name":'Het'
    }


#########################################################
#
#                Exception Handling                     #
#
#########################################################


from fastapi import FastAPI,status,HTTPException,Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app=FastAPI()

class UserNotFoundException(Exception):
    def __init__(self,name:str):
        self.name=name

# @app.get('/users/{user_id}')
# def get_user(user_id:int):
#     if user_id!=1:
#         raise HTTPException(
#             status_code=404,
#             detail='User Not Found'
#         )
#     return{
#         'id':1,
#         'name':'Het'
#     }

@app.exception_handler(UserNotFoundException)
def user_not_found_user(request:Request,exc:UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            'status':'error',
            'message':f'user {exc.name} not found'
        }
    )
@app.get('/user/{name}')
def get_user(name:str):
    if name!='Het':
        raise UserNotFoundException(name)
    return{
        'Name':name
    }