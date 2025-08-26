import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkcalendar import DateEntry
import mysql.connector
import csv

class HospitalManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("HOSPITAL - Advanced Patient Management")
        self.root.geometry("1300x750")
        self.root.configure(bg="#f0f8ff")
        
        self.setup_ui()
        self.setup_db()
        self.fetch_data()
        self.tree.bind("<Double-1>", self.on_double_click)

    def setup_db(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234",
            database="hospital_db"
        )
        self.cursor = self.conn.cursor()

    def setup_ui(self):
        # Header Frame
        header_frame = tk.Frame(self.root, bg="#004080")
        header_frame.pack(fill=tk.X)
        tk.Label(header_frame, text="VYAS HOSPITAL", font=("Arial", 24, "bold"), 
                bg="#004080", fg="white").pack(pady=10)

        # Search Frame
        search_frame = tk.Frame(self.root, bg="#f0f8ff")
        search_frame.pack(pady=10, fill=tk.X)
        self.search_var = tk.StringVar()
        ttk.Entry(search_frame, textvariable=self.search_var, width=40).pack(side=tk.LEFT, padx=10)
        ttk.Button(search_frame, text="Search", command=self.search_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(search_frame, text="Export CSV", command=self.export_csv).pack(side=tk.LEFT, padx=5)
        ttk.Button(search_frame, text="Show Statistics", command=self.show_stats).pack(side=tk.LEFT, padx=5)

        # Input Frame
        input_frame = tk.Frame(self.root, bg="#f0f8ff")
        input_frame.pack(fill=tk.X, padx=20)

        # Form Fields
        labels = [
            "Name", "Age", "Phone", "Address", "Disease", 
            "Check In", "Check Out", "Blood Group", 
            "Doctor Name", "Room No", "Room Type", "Price"
        ]
        self.entries = {}
        
        for i, label in enumerate(labels):
            row = i // 4
            col = (i % 4) * 2
            tk.Label(input_frame, text=label+":", bg="#f0f8ff").grid(row=row, column=col, sticky=tk.W, padx=5, pady=5)
            
            if label in ["Check In", "Check Out"]:
                entry = DateEntry(input_frame, width=12)
            elif label == "Blood Group":
                entry = ttk.Combobox(input_frame, values=["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
            elif label == "Room Type":
                entry = ttk.Combobox(input_frame, values=["General", "Private", "ICU", "Semi-Private"])
            else:
                entry = ttk.Entry(input_frame, width=15)
            
            entry.grid(row=row, column=col+1, padx=5, pady=5)
            self.entries[label] = entry

        # Gender Radio Buttons
        self.gender_var = tk.StringVar()
        tk.Label(input_frame, text="Gender:", bg="#f0f8ff").grid(row=2, column=6, sticky=tk.W)
        ttk.Radiobutton(input_frame, text="Male", variable=self.gender_var, value="Male").grid(row=2, column=7)
        ttk.Radiobutton(input_frame, text="Female", variable=self.gender_var, value="Female").grid(row=2, column=8)

        # Buttons
        btn_frame = tk.Frame(self.root, bg="#f0f8ff")
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="Add Patient", command=self.add_patient).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="Update", command=self.update_patient).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="Delete", command=self.delete_patient).grid(row=0, column=2, padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).grid(row=0, column=3, padx=5)

        # Treeview
        tree_frame = tk.Frame(self.root)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        columns = ["ID", "Name", "Gender", "Age", "Phone", "Address", "Disease", 
                  "Check In", "Check Out", "Blood Group", "Doctor Name", "Room No", 
                  "Room Type", "Price", "Status"]
        
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", selectmode="browse")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor=tk.CENTER)
        
        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

    def search_data(self):
        query = self.search_var.get()
        try:
            self.cursor.execute("""
                SELECT patient_id, name, gender, age, phone, address, disease,
                       check_in, check_out, blood_group, doctor_name, room_no,
                       room_type, price, IF(check_out IS NULL, 'Admitted', 'Discharged')
                FROM patient_admit 
                WHERE name LIKE %s 
                   OR phone LIKE %s 
                   OR patient_id LIKE %s
                """, (f"%{query}%", f"%{query}%", f"%{query}%"))
            self.update_treeview()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Search failed: {err}")

    def add_patient(self):
        try:
            self.cursor.execute("""
                INSERT INTO patient_admit 
                (name, gender, age, phone, address, disease, check_in,
                 check_out, blood_group, doctor_name, room_no, room_type, price)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                self.entries["Name"].get(),
                self.gender_var.get(),
                int(self.entries["Age"].get()),
                self.entries["Phone"].get(),
                self.entries["Address"].get(),
                self.entries["Disease"].get(),
                self.entries["Check In"].get_date(),
                self.entries["Check Out"].get_date() if self.entries["Check Out"].get() else None,
                self.entries["Blood Group"].get(),
                self.entries["Doctor Name"].get(),
                int(self.entries["Room No"].get()),
                self.entries["Room Type"].get(),
                float(self.entries["Price"].get())
            ))
            self.conn.commit()
            self.fetch_data()
            messagebox.showinfo("Success", "Patient added successfully!")
            self.clear_form()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add patient: {str(e)}")

    def fetch_data(self):
        self.cursor.execute("""
            SELECT patient_id, name, gender, age, phone, address, disease,
                   check_in, check_out, blood_group, doctor_name, room_no,
                   room_type, price, IF(check_out IS NULL, 'Admitted', 'Discharged')
            FROM patient_admit
        """)
        self.update_treeview()

    def update_treeview(self):
        self.tree.delete(*self.tree.get_children())
        for row in self.cursor.fetchall():
            self.tree.insert("", tk.END, values=row)

    def export_csv(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".csv")
        if file_path:
            with open(file_path, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([col for col in self.tree["columns"]])
                for row in self.tree.get_children():
                    writer.writerow(self.tree.item(row)["values"])

    def show_stats(self):
        self.cursor.execute("""
            SELECT 
                COUNT(*) AS total_patients,
                SUM(IF(check_out IS NULL, 1, 0)) AS current_patients,
                AVG(age) AS average_age,
                SUM(price) AS total_revenue
            FROM patient_admit
        """)
        stats = self.cursor.fetchone()
        message = f"""Statistics:
        Total Patients: {stats[0]}
        Current Admissions: {stats[1]}
        Average Age: {stats[2]:.1f}
        Total Revenue: ₹{stats[3]:.2f}"""
        messagebox.showinfo("Hospital Statistics", message)

    def on_double_click(self, event):
        item = self.tree.selection()[0]
        values = self.tree.item(item, "values")
        self.clear_form()
        
        # Populate form fields
        self.entries["Name"].insert(0, values[1])
        self.gender_var.set(values[2])
        self.entries["Age"].insert(0, values[3])
        self.entries["Phone"].insert(0, values[4])
        self.entries["Address"].insert(0, values[5])
        self.entries["Disease"].insert(0, values[6])
        # ... populate other fields similarly

    def clear_form(self):
        for entry in self.entries.values():
            if isinstance(entry, ttk.Entry) or isinstance(entry, DateEntry):
                entry.delete(0, tk.END)
            elif isinstance(entry, ttk.Combobox):
                entry.set('')
        self.gender_var.set("")

    def update_patient(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a patient to update")
            return
        
        try:
            patient_id = self.tree.item(selected_item[0], "values")[0]
            self.cursor.execute("""
                UPDATE patient_admit SET 
                name=%s, gender=%s, age=%s, phone=%s, address=%s, disease=%s,
                check_in=%s, check_out=%s, blood_group=%s, doctor_name=%s, 
                room_no=%s, room_type=%s, price=%s
                WHERE patient_id=%s
            """, (
                self.entries["Name"].get(),
                self.gender_var.get(),
                int(self.entries["Age"].get()),
                self.entries["Phone"].get(),
                self.entries["Address"].get(),
                self.entries["Disease"].get(),
                self.entries["Check In"].get_date(),
                self.entries["Check Out"].get_date() if self.entries["Check Out"].get() else None,
                self.entries["Blood Group"].get(),
                self.entries["Doctor Name"].get(),
                int(self.entries["Room No"].get()),
                self.entries["Room Type"].get(),
                float(self.entries["Price"].get()),
                patient_id
            ))
            self.conn.commit()
            self.fetch_data()
            messagebox.showinfo("Success", "Patient updated successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update patient: {str(e)}")

    def delete_patient(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a patient to delete")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this patient?"):
            try:
                patient_id = self.tree.item(selected_item[0], "values")[0]
                self.cursor.execute("DELETE FROM patient_admit WHERE patient_id=%s", (patient_id,))
                self.conn.commit()
                self.fetch_data()
                messagebox.showinfo("Success", "Patient deleted successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete patient: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalManagementSystem(root)
    root.mainloop()