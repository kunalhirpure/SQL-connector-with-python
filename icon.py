import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import mysql.connector

# Database connection (Update with your credentials)
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="hospital_db"
    )

def fetch_data():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patient_admit")
    rows = cursor.fetchall()
    conn.close()
    for row in rows:
        tree.insert("", tk.END, values=row)

def add_patient():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO patient_admit (patient_id, name, gender, age, phone, address, disease, check_in, blood_group, doctor_name, check_out, room_no, room_type, price) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                   (patient_id_entry.get(), name_entry.get(), gender_var.get(), age_entry.get(), phone_entry.get(), address_entry.get(), disease_entry.get(), checkin_entry.get(), blood_group_entry.get(), doctor_name_entry.get(), checkout_entry.get(), room_no_entry.get(), room_type_entry.get(), price_entry.get()))
    conn.commit()
    conn.close()
    tree.insert("", tk.END, values=(patient_id_entry.get(), name_entry.get(), gender_var.get(), age_entry.get(), phone_entry.get(), address_entry.get(), disease_entry.get(), checkin_entry.get(), blood_group_entry.get(), doctor_name_entry.get(), checkout_entry.get(), room_no_entry.get(), room_type_entry.get(), price_entry.get()))

# GUI Setup
root = tk.Tk()
root.title("VYAS HOSPITAL - Patient Admit")
root.geometry("1000x600")
root.configure(bg="#90EE90")

# Sidebar Menu
menu_frame = tk.Frame(root, bg="#FFA07A", width=200, height=600)
menu_frame.pack(side=tk.LEFT, fill=tk.Y)

menu_items = ["Home", "Patient Registration", "Patient Admit", "Registration Information", "Admit Information", "Staff Registration", "Staff Information", "Registration Record", "Staff Record", "Generate Bill", "Bill Record", "Appointment"]

for item in menu_items:
    btn = tk.Button(menu_frame, text=item, bg="#FF8C00", fg="white", font=("Arial", 10, "bold"), width=20)
    btn.pack(pady=2)

# Main Frame
main_frame = tk.Frame(root, bg="#90EE90")
main_frame.pack(fill=tk.BOTH, expand=True)

# Labels and Entry Widgets
labels = ["Patient ID", "Name", "Gender", "Age", "Phone", "Address", "Disease", "Check In", "Blood Group", "Doctor Name", "Check OUT", "Room No.", "Room Type", "Price"]

entries = {}
gender_var = tk.StringVar()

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

# Assign Entry Variables
patient_id_entry = entries["Patient ID"]
name_entry = entries["Name"]
age_entry = entries["Age"]
phone_entry = entries["Phone"]
address_entry = entries["Address"]
disease_entry = entries["Disease"]
checkin_entry = entries["Check In"]
blood_group_entry = entries["Blood Group"]
doctor_name_entry = entries["Doctor Name"]
checkout_entry = entries["Check OUT"]
room_no_entry = entries["Room No."]
room_type_entry = entries["Room Type"]
price_entry = entries["Price"]

# Add Button with Icon
add_icon = ImageTk.PhotoImage(Image.open("himage.webp"))  # Ensure you have an image named 'add_icon.png'
add_button = tk.Button(main_frame, image=add_icon, text="Add", compound=tk.LEFT, bg="#FFD700", command=add_patient)
add_button.grid(row=i, column=1, pady=10)

i += 1

# Treeview Table
columns = ("Patient ID", "Name", "Gender", "Age", "Phone", "Address", "Disease", "Check In", "Blood Group", "Doctor Name", "Check OUT", "Room No.", "Room Type", "Price")
tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=80)

tree.pack(fill=tk.BOTH, expand=True)
fetch_data()

root.mainloop()
