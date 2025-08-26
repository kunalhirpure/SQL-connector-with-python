import tkinter as tk
import mysql.connector
from tkinter import messagebox

# Database connection details
host = "localhost"        # Change to your MySQL server IP if remote
user = "root"        # Replace with your MySQL username
password = "1234" # Replace with your MySQL password
database = "kunal" # Replace with your database name

def delete():
    id = entry_delete.get()
    conn = mysql.connector.connect(
    host=host,
    user=user,
    password=password,
    database=database

    )
    cursor = conn.cursor()
    t=(id)
    delete_query = f"""
    delete from student where id ={t};
                """
    print("Executed")
          
    cursor.execute(delete_query)
    print(1)
    conn.commit()
    cursor.close()
    conn.close()

        

def save():
    id = entry_delete.get()
    name = entry_name.get()
    age  = entry_age.get()
    gender = entry_gender.get()

    if id and name and age and gender:
        try:
            conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
            cursor = conn.cursor()

            insert_query = """
            INSERT INTO student (Id, Name, Age,Gender)
            VALUES (%s, %s, %s, %s)
                """
            
            cursor.execute(insert_query,(id,name,age,gender))
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Sucess","Student details saved to databse!")
            
            entry_delete.delete(0,tk.END)
            entry_name.delete(0,tk.END)
            entry_age.delete(0,tk.END)
           
            entry_gender.delete(0,tk.END)
        except mysql.connector.Error as err:
            messagebox.showerror("Databse Error",f"Error:{err}")
    else:
        messagebox.showwarning("Warning","Please fill all fields")


root = tk.Tk()
root.title("Student Form")
root.geometry("400x500")

tk.Label(root,text="Id :").grid(row=0,column=0,padx=30,pady=15)
entry_delete = tk.Entry(root)
entry_delete.grid(row=0,column=1)

tk.Label(root,text="Name :").grid(row=1,column=0,padx=30,pady=15)
entry_name = tk.Entry(root)
entry_name.grid(row=1,column=1)


tk.Label(root,text="Age :").grid(row=2,column=0,padx=30,pady=15)
entry_age = tk.Entry(root)
entry_age.grid(row=2,column=1)


tk.Label(root,text="Gender :").grid(row=3,column=0,padx=30,pady=15)
entry_gender = tk.Entry(root)
entry_gender.grid(row=3,column=1)


tk.Button(root,text="Save",command=save).grid(row=4,column=1,pady=5)

tk.Button(root,text="Delete",command=delete).grid(row=5,column=1,pady=5)

root.mainloop()