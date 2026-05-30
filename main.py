
from fastapi import FastAPI 
import mysql.connector 

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    database="api_crud",
    password="Krishnasri@#8725"
 
)
cursor_obj=conn.cursor(dictionary=True)

app=FastAPI()  # object of FastAPI


@app.post("/add_e") 
def add_employee__(new_data: dict):
    name=new_data["n"]
    email=new_data["e"]
    dept=new_data["d"]
    query="insert into emps(name,email,department)values(%s,%s,%s)"
    values=(name,email,dept)
    cursor_obj.execute(query,values)
    conn.commit()
    return {
        
        "msg":f"{name} added successfully" 
    }
    
@app.get("/get_e") 
def get_employees():
    query="select * from emps"
    cursor_obj.execute(query)
    data=cursor_obj.fetchall()
    return data


@app.delete("/delete_emp/{emp_id}")
def delete_employee(emp_id :int):
    query="delete from emps where id=%s"
    values=(emp_id,)
    cursor_obj.execute(query,values)
    conn.commit()
    return {
        
        "msg deleted":f"the employee with {emp_id} is deleted successfully"
    }
  
  
@app.get("/get_single_employee/{emp_id}")  
def  get_single_emp__(emp_id:int):
    query="select * from emps where id=%s"
    values=(emp_id,)
    cursor_obj.execute(query,values)
    emp_data=cursor_obj.fetchone()
    return{
        
        "emp_data":emp_data
    }
    
@app.put("/update_employee/{emp_id}")
def update_employee__(emp_id:int,updated_emp_data:dict):
    query="update emps set name=%s,email=%s,department=%s  where id=%s"    
    values=(updated_emp_data['n'],updated_emp_data['e'],updated_emp_data['d'],emp_id)
    cursor_obj.execute(query,values)
    conn.commit()
    return{
        
        "updated_msg":f"{emp_id} emp updated"
    }


  


