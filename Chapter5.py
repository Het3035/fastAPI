###################################################
#
#               Dependency Injection              #
#
###################################################

'''
Dependency Injection (DI) is a technique in which a function receives the resources or functionality it needs from another function instead of creating those resources itself.

In simple words:
Instead of writing the same code repeatedly in multiple API endpoints, we create a common function and reuse it wherever needed.

'''

from fastapi import FastAPI,Depends,Header,HTTPException
from pydantic import BaseModel

app=FastAPI()

def verify_token(token:str=Header(None)):
    if token!='mysecrettoken':
        raise HTTPException(
            status_code=401,
            detail="Unaurthorized"
        )
    return{
        'Message':'Aurthorized User'
    }
@app.get('/secure-data')
def secure_data(user=Depends(verify_token)):
    return{
        'message':'Secure data Accessed',
        'user':user
    }
def get_user():
    return{
        'Name':'Guest'
    }

@app.get('/Profile')
def profile(user=Depends(get_user)):
    return user

@app.get('/Dashboard')
def dashboard(user=Depends(get_user)):
    return user