################################################
##                                            ##
##              Todo Application              ##
##                                            ##
################################################


from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()


todos=[]

class TODO(BaseModel):
    id:int
    title:str
    completed:bool

@app.post('/todos')
def create_todos(todo:TODO):
    todos.append(todo)
    return{
    'message':'Todo Added',
    'data':todo
    }

@app.get('/todos')
def get_todos():
    return todos

@app.get('/todos/{todo_id}')
def get_todo(todo_id:int):
    for todo in todos:
       if todo.id==todo_id:
            return todo
    return {'message':'No Todo Found'}

@app.put('/todos/{todo_id}')
def update_todo(todo_id:int,updateTodo:TODO):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            todos[index]=updateTodo
            return
        {
            'message':'Todo Updated Successfully',
            'data':updateTodo
        }
    return
{
    'error':'Error to Update Todo'
}
@app.delete('/todos/{todo_id}')
def delete_todo(todo_id:int):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            todos.pop(index)    #in pop method if you doesn't provide index then if deletes last element otherwise it deletes specific index element which you are provided
            return
        {
               'message':'Todo Deleted Successfully'
        }
    return {'error':'Error to Delete Todo'}
    
        

