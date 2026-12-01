######################################################
#
#                  Response Model                    #
#
######################################################

# 1). Response Validation
# 2). Hide Sensitive Data
# 3). Output Formatting


''' 
    Response Model is used when you are dealing with sensitive data like Password,CVV,confidential Details
    then you need to use concept of Response Model.

    Request Model: Collecting Data from Client and send it via a Server.

    Response Model: It shows data in proper manner hide cofidential details like password and CVV.
'''
from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class User(BaseModel):
    name:str
    age:int
    password:str

class UserResponse(BaseModel):
    name:str
    age:int

@app.get('/user',response_model=UserResponse)
def get_user():
    return{
    'name':'Het',
    'age':19,
    'password':'12345'
}
