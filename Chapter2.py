from pydantic import BaseModel,Field,EmailStr
from fastapi import FastAPI


###########################################################

##            Pyndantic Model for User Creation          ##

###########################################################



# app=FastAPI()

# class User(BaseModel):
#     name:str
#     age:int
#     email:str

# @app.post('/createUser')
# def create_user(user:User):
#     return{
#         'message':'User Created',
#         'user':user
#     }




###########################################################

##            Pyndantic Model for User Creation          ##

###########################################################

# app=FastAPI()

# class User(BaseModel):
#     name:str=Field(min_length=3)
#     age:int=Field(ge=18)
#     email:EmailStr
#     phone:str|None=Field(default=None,max_length=10,min_length=10)

# @app.post('/create-user')
# def create_user(user:User):
#     return
#     {
#     'message':'User Created',
#     'user':user
#     }


###########################################################

##            Product Model with Validation Pydantic     ##

###########################################################

app=FastAPI()

class Product(BaseModel):
    product_name:str=Field(min_length=3)
    price:int=Field(gt=0)
    quantity:int=Field(ge=1,le=100)
    discount:int=Field(default=0,ge=0,le=90)

@app.post('/products')
def products(product:Product):
    return
    {
    'message':'Product Fetched Successfully',
    'product':product
    } 
