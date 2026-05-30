import streamlit as st 
import requests 
import pandas as pd
server_loc="http://127.0.0.1:8000" 

st.title("CRUD operations using API")


opt=st.sidebar.selectbox("choose operation:--",["add_employee","view_employee",
                                                "update_employee","delete_employee"
                                                
                                                ])

if opt =="add_employee":
    st.header("Adding Employee")
    with st.form("adding"):
        name= st.text_input("Name")
        email=st.text_input("Email")
        dept=st.selectbox("department",["","dev","tester","aws","devops","ai/ml engineer","gen_ai/agentic_ai devloper"])
        btn=st.form_submit_button("AddEmployee")
    if btn:
        new_data={
            "n":name,
            "e":email,
            "d":dept, 
            }
        
        res=requests.post(f"{server_loc}/add_e",json=new_data)     # post(1,2)    # 2 urguments 1.url(server running location) 2.data to be sent as json format
        # st.write(res.json()) #incming json formatted response-python dictionary
        st.write(res.status_code)
        st.write(res.text)
        st.success("student added successfully")
elif opt =="view_employee":
    if st.button("GetEmps"):
        st.header("viewing Employees")
        res=requests.get(f"{server_loc}/get_e")
        all_emp_data=res.json()
        df=pd.DataFrame(all_emp_data)
        st.dataframe(df)
       
        
        
elif opt =="update_employee":
    st.header("updating Employee")
    emp_id=st.number_input("Enter emp_id ",min_value=1,step=1)
    if st.button("fetchEmpdata"):
        res=requests.get(f"{server_loc}/get_single_employee/{emp_id}")
        st.write(res.json())
        if res.status_code==200:
           
            
            st.session_state.name=res.json()["emp_data"]["name"]
            st.session_state.email=res.json()["emp_data"]["email"]
            st.session_state.department=res.json()["emp_data"]["department"]
    name = st.text_input("name",value=st.session_state.name)
    email = st.text_input("email",value=st.session_state.email)
    department = st.text_input("department",value=st.session_state.department)        
    if st.button("UpadteEmployee"):
        updated_emp_data={
                 "n":name,
                 "e":email,
                 "d":department
                       
                }
        res=requests.put(f"{server_loc}/update_employee/{emp_id}",json=updated_emp_data)
        if res.status_code==200:
            st.success(res.json()["updated_msg"])
                
    
        
    
    
    
elif opt =="delete_employee":
    
    st.header("delete Employee") 
    st.header("viewing Employees")
    res=requests.get(f"{server_loc}/get_e")
    all_emp_data=res.json()
    df=pd.DataFrame(all_emp_data)
    st.dataframe(df)
       
    
    emp_id_to_delete=st.number_input("Enter emp id to delete :--",step=1)
    if st.button("Delete"):
        
        res=requests.delete(f"{server_loc}/delete_emp/{emp_id_to_delete}") 
        if res.status_code==200:
            st.write(res.json())
            st.info(res.json()["msg deleted"])
         