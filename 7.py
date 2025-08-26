import tkinter as tk
from tkinter import ttk, messagebox, PhotoImage, Label
import mysql.connector
from PIL import Image, ImageTk  # For handling background images



# Database Connection
def connect_db():
    return mysql.connector.connect(host="localhost", user="root", password="1234", database="kunal")


def execute_query(query, params=()):
    con = connect_db()
    cursor = con.cursor()
    cursor.execute(query, params)
    con.commit()
    con.close()


# CRUD Operations
def insert_data():
    if not id_var.get().isdigit():
        messagebox.showerror("Error", "ID must be a valid integer!")
        return
    if not age_var.get().isdigit():
        messagebox.showerror("Error", "Age must be a valid integer!")
        return

    execute_query("INSERT INTO student (Id, Name, Age, Course) VALUES (%s, %s, %s, %s)",
                  (int(id_var.get()), name_var.get(), int(age_var.get()), course_var.get()))
    refresh_data("Record inserted successfully!")


def update_data():
    if not id_var.get().isdigit():
        messagebox.showerror("Error", "ID must be a valid integer!")
        return
    if not age_var.get().isdigit():
        messagebox.showerror("Error", "Age must be a valid integer!")
        return

    execute_query("UPDATE student SET Name=%s, Age=%s, Course=%s WHERE Id=%s",
                  (name_var.get(), int(age_var.get()), course_var.get(), int(id_var.get())))
    refresh_data("Record updated successfully!")


def delete_data():
    if not id_var.get().isdigit():
        messagebox.showerror("Error", "Please enter a valid ID to delete!")
        return

    con = connect_db()
    cursor = con.cursor()
    cursor.execute("SELECT * FROM student WHERE Id=%s", (int(id_var.get()),))
    if not cursor.fetchone():
        messagebox.showerror("Error", "No record found with this ID!")
        con.close()
        return

    execute_query("DELETE FROM student WHERE Id=%s", (int(id_var.get()),))
    refresh_data("Record deleted successfully!")

def fetch_data():
    con = connect_db()
    cursor = con.cursor()
    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()
    con.close()

    student_table.delete(*student_table.get_children())

    if not rows:
        return

    for row in rows:
        student_table.insert("", tk.END, values=row)


def refresh_data(msg=""):
    fetch_data()
    clear_fields()
    if msg:
        messagebox.showinfo("Success", msg)


def get_selected(event):
    selected_item = student_table.focus()
    values = student_table.item(selected_item, 'values')
    if values:
        id_var.set(values[0])
        name_var.set(values[1])
        age_var.set(values[2])
        course_var.set(values[3])


def clear_fields():
    id_var.set("")
    name_var.set("")
    age_var.set("")
    course_var.set("")


# GUI Setup
root = tk.Tk()
root.title("Student Management System")
root.geometry("600x500")

try:
    bg_image = Image.open("th.png") 
    bg_image = bg_image.resize((700, 500), Image.Resampling.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_image)
    bg_label = tk.Label(root, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
except FileNotFoundError:
    messagebox.showwarning("Warning", "Background image not found. Default color applied.")


# Variables
id_var, name_var, age_var, course_var = tk.StringVar(), tk.StringVar(), tk.StringVar(), tk.StringVar()

# Form
frame = tk.Frame(root, bg="white", padx=10, pady=10)
frame.pack(pady=10)

for i, (label, var) in enumerate([("ID", id_var), ("Name", name_var), ("Age", age_var), ("Course", course_var)]):
    ttk.Label(frame, text=label).grid(row=i, column=0, padx=5, pady=5)
    ttk.Entry(frame, textvariable=var, width=30).grid(row=i, column=1, padx=5, pady=5)

# Buttons
button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=10)

for i, (text, command) in enumerate([("Insert", insert_data), ("Update", update_data),
                                     ("Delete", delete_data), ("Clear", clear_fields)]):
    ttk.Button(button_frame, text=text, command=command).grid(row=0, column=i, padx=10)

# Table
columns = ("Id", "Name", "Age", "Course")
student_table = ttk.Treeview(root, columns=columns, show="headings", height=10)

for col in columns:
    student_table.heading(col, text=col.capitalize())
    student_table.column(col, width=150, anchor="center")

student_table.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
student_table.bind("<ButtonRelease-1>", get_selected)

fetch_data()
root.mainloop()
