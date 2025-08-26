import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector

def connect_db():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234",
            database="hospital_db"
        )
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error connecting to database: {err}")
        return None

def fetch_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM patient_admit")
        rows = cursor.fetchall()
        conn.close()
        tree.delete(*tree.get_children())
        for row in rows:
            tree.insert("", tk.END, values=row)

def add_patient():
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO patient_admit 
                (patient_id, name, gender, age, phone, address, disease, check_in, blood_group, doctor_name, check_out, room_no, room_type, price)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                patient_id_entry.get(), name_entry.get(), gender_var.get(), age_entry.get(), phone_entry.get(),
                address_entry.get(), disease_entry.get(), checkin_entry.get(), blood_group_entry.get(),
                doctor_name_entry.get(), checkout_entry.get(), room_no_entry.get(), room_type_entry.get(),
                price_entry.get()
            ))
            conn.commit()
            fetch_data()
            messagebox.showinfo("Success", "Patient added successfully!")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to add patient: {err}")
        finally:
            conn.close()

def delete_patient():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Warning", "Please select a patient to delete")
        return
    
    patient_id = tree.item(selected_item, "values")[0]
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM patient_admit WHERE patient_id=%s", (patient_id,))
            conn.commit()
            fetch_data()
            messagebox.showinfo("Success", "Patient record deleted")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to delete patient: {err}")
        finally:
            conn.close()

def update_patient():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Warning", "Please select a patient to update")
        return
    
    patient_id = tree.item(selected_item, "values")[0]
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE patient_admit SET name=%s, gender=%s, age=%s, phone=%s, address=%s, disease=%s,
                check_in=%s, blood_group=%s, doctor_name=%s, check_out=%s, room_no=%s, room_type=%s, price=%s
                WHERE patient_id=%s
            """, (
                name_entry.get(), gender_var.get(), age_entry.get(), phone_entry.get(), address_entry.get(),
                disease_entry.get(), checkin_entry.get(), blood_group_entry.get(), doctor_name_entry.get(),
                checkout_entry.get(), room_no_entry.get(), room_type_entry.get(), price_entry.get(), patient_id
            ))
            conn.commit()
            fetch_data()
            messagebox.showinfo("Success", "Patient record updated")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to update patient: {err}")
        finally:
            conn.close()

root = tk.Tk()
root.title("VYAS HOSPITAL - Patient Admit")
root.geometry("1100x650")
root.configure(bg="#90EE90")

gender_var = tk.StringVar()
entries = {}
labels = ["Patient ID", "Name", "Gender", "Age", "Phone", "Address", "Disease", "Check In", "Blood Group", "Doctor Name", "Check OUT", "Room No.", "Room Type", "Price"]

main_frame = tk.Frame(root, bg="#90EE90")
main_frame.pack(fill=tk.BOTH, expand=True)

i = 0
for label in labels:
    tk.Label(main_frame, text=label + ":", bg="#90EE90", font=("Arial", 10, "bold")).grid(row=i, column=0, padx=10, pady=5, sticky=tk.W)
    if label == "Gender":
        tk.Radiobutton(main_frame, text="Male", variable=gender_var, value="Male", bg="#90EE90").grid(row=i, column=1)
        tk.Radiobutton(main_frame, text="Female", variable=gender_var, value="Female", bg="#90EE90").grid(row=i, column=2)
    else:
        entry = tk.Entry(main_frame)
        entry.grid(row=i, column=1, padx=10, pady=5)
        entries[label] = entry
    i += 1

(patient_id_entry, name_entry, age_entry, phone_entry, address_entry, disease_entry, checkin_entry,
blood_group_entry, doctor_name_entry, checkout_entry, room_no_entry, room_type_entry, price_entry) = \
    (entries[lbl] for lbl in labels if lbl != "Gender")

button_frame = tk.Frame(main_frame, bg="#90EE90")
button_frame.grid(row=i, column=0, columnspan=2, pady=10)

tk.Button(button_frame, text="Add", bg="#FFD700", command=add_patient).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Update", bg="#87CEEB", command=update_patient).grid(row=0, column=1, padx=5)
tk.Button(button_frame, text="Delete", bg="#FF4500", command=delete_patient).grid(row=0, column=2, padx=5)
tk.Button(button_frame, text="Refresh", bg="#32CD32", command=fetch_data).grid(row=0, column=3, padx=5)

tree_frame = tk.Frame(root)
tree_frame.pack(fill=tk.BOTH, expand=True)

columns = labels
tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=80)
tree.pack(fill=tk.BOTH, expand=True)

fetch_data()
root.mainloop()