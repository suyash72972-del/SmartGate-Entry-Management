import tkinter as tk
from tkinter import ttk, messagebox, filedialog


class SmartGateUI:
    def __init__(self, root, app):
        self.root = root
        self.app = app
        self.root.title("SmartGate - Visitor & Intern Entry Management")
        self.root.geometry("1180x700")
        self.root.minsize(1100, 650)

        self._build_ui()

    def _build_ui(self):
        self.root.configure(bg="#f5f7fb")
        self.root.bind("<Return>", lambda event: self.save_entry())

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", rowheight=28, fieldbackground="#ffffff", background="#ffffff")
        style.map("Treeview", background=[("selected", "#dbeafe")], foreground=[("selected", "#111827")])

        title = tk.Label(
            self.root,
            text="SmartGate Entry Management",
            font=("Segoe UI", 20, "bold"),
            bg="#f5f7fb",
            fg="#1f2937",
        )
        title.pack(pady=(20, 10))

        subtitle = tk.Label(
            self.root,
            text="Register visitors and interns, then manage their entry records.",
            font=("Segoe UI", 10),
            bg="#f5f7fb",
            fg="#4b5563",
        )
        subtitle.pack(pady=(0, 18))

        main_frame = tk.Frame(self.root, bg="#f5f7fb")
        main_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        form_frame = tk.LabelFrame(main_frame, text="Entry Form", padx=15, pady=15, bg="#ffffff")
        form_frame.pack(side="left", fill="y", padx=(0, 15))

        table_frame = tk.LabelFrame(main_frame, text="Records", padx=10, pady=10, bg="#ffffff")
        table_frame.pack(side="right", fill="both", expand=True)

        form_frame.configure(width=360)
        form_frame.pack_propagate(False)

        fields = [
            ("Full Name", "full_name"),
            ("Phone Number", "phone_number"),
            ("Person Type", "person_type"),
            ("Department or Host", "department_or_host"),
            ("Purpose of Visit", "purpose"),
            ("Visit Date", "visit_date"),
            ("Check-in Time", "check_in_time"),
            ("Check-out Time", "check_out_time"),
            ("Remarks", "remarks"),
        ]

        self.entries = {}
        self.form_values = {}

        for label_text, key in fields:
            row = tk.Frame(form_frame, bg="#ffffff")
            row.pack(fill="x", pady=4)

            tk.Label(row, text=label_text, width=18, anchor="w", bg="#ffffff").pack(side="left")

            if key == "person_type":
                var = tk.StringVar(value="Visitor")
                combo = ttk.Combobox(row, textvariable=var, state="readonly", width=24)
                combo["values"] = ("Visitor", "Intern")
                combo.pack(side="left")
                self.entries[key] = combo
                self.form_values[key] = var
            elif key == "remarks":
                entry = tk.Entry(row, width=28)
                entry.pack(side="left")
                self.entries[key] = entry
                self.form_values[key] = entry
            else:
                entry = tk.Entry(row, width=28)
                entry.pack(side="left")
                self.entries[key] = entry
                self.form_values[key] = entry

        button_frame = tk.Frame(form_frame, bg="#ffffff")
        button_frame.pack(fill="x", pady=(16, 0))

        tk.Button(button_frame, text="Save Entry", width=16, command=self.save_entry, bg="#2563eb", fg="white").pack(side="left", padx=(0, 8))
        tk.Button(button_frame, text="Clear", width=12, command=self.clear_form, bg="#6b7280", fg="white").pack(side="left")

        self.mode_var = tk.StringVar(value="Mode: Add New")
        tk.Label(form_frame, textvariable=self.mode_var, bg="#ffffff", fg="#2563eb", anchor="w", font=("Segoe UI", 9, "bold")).pack(fill="x", pady=(8, 0))

        search_frame = tk.Frame(table_frame, bg="#ffffff")
        search_frame.pack(fill="x", pady=(0, 8))

        self.count_var = tk.StringVar(value="Total records: 0")
        tk.Label(search_frame, textvariable=self.count_var, bg="#ffffff", fg="#1f2937", font=("Segoe UI", 9, "bold")).pack(side="left")
        tk.Label(search_frame, text="Search by name or phone", bg="#ffffff").pack(side="left", padx=(12, 0))
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side="left", padx=(8, 8))
        tk.Button(search_frame, text="Search", command=self.search_records, bg="#2563eb", fg="white").pack(side="left")
        tk.Button(search_frame, text="Show All", command=self.load_records, bg="#4b5563", fg="white").pack(side="left", padx=(8, 0))
        tk.Button(search_frame, text="Today", command=self.load_today_records, bg="#059669", fg="white").pack(side="left", padx=(8, 0))

        columns = (
            "id",
            "full_name",
            "phone_number",
            "person_type",
            "department_or_host",
            "purpose",
            "visit_date",
            "check_in_time",
            "check_out_time",
            "remarks",
        )
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=18)
        self.tree.bind("<Double-1>", lambda event: self.update_selected())

        self.tree.heading("id", text="ID")
        self.tree.heading("full_name", text="Full Name")
        self.tree.heading("phone_number", text="Phone")
        self.tree.heading("person_type", text="Type")
        self.tree.heading("department_or_host", text="Department/Host")
        self.tree.heading("purpose", text="Purpose")
        self.tree.heading("visit_date", text="Visit Date")
        self.tree.heading("check_in_time", text="Check-in")
        self.tree.heading("check_out_time", text="Check-out")
        self.tree.heading("remarks", text="Remarks")

        self.tree.column("id", width=40, anchor="center")
        self.tree.column("full_name", width=120)
        self.tree.column("phone_number", width=100)
        self.tree.column("person_type", width=70)
        self.tree.column("department_or_host", width=120)
        self.tree.column("purpose", width=140)
        self.tree.column("visit_date", width=90)
        self.tree.column("check_in_time", width=90)
        self.tree.column("check_out_time", width=90)
        self.tree.column("remarks", width=140)

        self.tree.pack(fill="both", expand=True)

        action_frame = tk.Frame(table_frame, bg="#ffffff")
        action_frame.pack(fill="x", pady=(8, 0))

        tk.Button(action_frame, text="Update Selected", command=self.update_selected, bg="#f59e0b", fg="white").pack(side="left", padx=(0, 8))
        tk.Button(action_frame, text="Delete Selected", command=self.delete_selected, bg="#dc2626", fg="white").pack(side="left")
        tk.Button(action_frame, text="Clear Selection", command=self.clear_selection, bg="#4b5563", fg="white").pack(side="left", padx=(8, 0))
        tk.Button(action_frame, text="Clear All", command=self.clear_all_records, bg="#b91c1c", fg="white").pack(side="left", padx=(8, 0))
        tk.Button(action_frame, text="Export", command=self.export_records, bg="#0f766e", fg="white").pack(side="left", padx=(8, 0))

        self.status_var = tk.StringVar(value="Ready")
        self.today_count_var = tk.StringVar(value="Today: 0")
        self.type_count_var = tk.StringVar(value="Visitors: 0 | Interns: 0")
        info_frame = tk.Frame(table_frame, bg="#ffffff")
        info_frame.pack(fill="x", pady=(6, 0))
        tk.Label(info_frame, textvariable=self.today_count_var, bg="#ffffff", fg="#2563eb", font=("Segoe UI", 9, "bold")).pack(side="left")
        tk.Label(info_frame, textvariable=self.type_count_var, bg="#ffffff", fg="#7c3aed", font=("Segoe UI", 9, "bold")).pack(side="left", padx=(12, 0))
        tk.Label(info_frame, textvariable=self.status_var, bg="#ffffff", fg="#4b5563", anchor="w").pack(side="left", padx=(12, 0))

        self.load_records()
        self.entries["full_name"].focus_set()

    def get_form_data(self):
        data = {}
        for key, widget in self.entries.items():
            if isinstance(widget, ttk.Combobox):
                data[key] = widget.get().strip()
            else:
                data[key] = widget.get().strip()
        return data

    def clear_form(self):
        self.app.is_editing = False
        self.app.selected_id = None
        self.mode_var.set("Mode: Add New")
        for key, widget in self.entries.items():
            if isinstance(widget, ttk.Combobox):
                widget.set("Visitor")
            else:
                widget.delete(0, tk.END)
        self.status_var.set("Form cleared. You can add a new entry.")

    def validate_form(self, data):
        required_fields = [
            ("full_name", "Full Name"),
            ("phone_number", "Phone Number"),
            ("person_type", "Person Type"),
            ("department_or_host", "Department or Host"),
            ("purpose", "Purpose of Visit"),
            ("visit_date", "Visit Date"),
            ("check_in_time", "Check-in Time"),
        ]

        for key, label in required_fields:
            if not data.get(key, "").strip():
                messagebox.showerror("Validation Error", f"{label} is required.")
                return False

        phone = data.get("phone_number", "")
        if len(phone) < 7:
            messagebox.showerror("Validation Error", "Phone number must be at least 7 digits.")
            return False

        if not phone.isdigit():
            messagebox.showerror("Validation Error", "Phone number should contain only digits.")
            return False

        return True

    def save_entry(self):
        data = self.get_form_data()
        if not self.validate_form(data):
            return

        if self.app.is_editing:
            self.app.update_record(self.app.selected_id, data)
            messagebox.showinfo("Success", "Record updated successfully.")
            self.app.is_editing = False
            self.app.selected_id = None
            self.mode_var.set("Mode: Add New")
        else:
            self.app.add_record(data)
            messagebox.showinfo("Success", "Record saved successfully.")

        self.clear_form()
        self.load_records()

    def load_records(self):
        records = self.app.get_all_records()
        for item in self.tree.get_children():
            self.tree.delete(item)

        for record in records:
            self.tree.insert(
                "",
                "end",
                values=(
                    record["id"],
                    record["full_name"],
                    record["phone_number"],
                    record["person_type"],
                    record["department_or_host"],
                    record["purpose"],
                    record["visit_date"],
                    record["check_in_time"],
                    record["check_out_time"],
                    record["remarks"],
                ),
            )

        self.count_var.set(f"Total records: {len(records)}")
        visitors, interns = self.app.get_person_type_counts()
        self.type_count_var.set(f"Visitors: {visitors} | Interns: {interns}")
        self.today_count_var.set(f"Today: {self.app.get_today_count()}")
        self.status_var.set(f"{len(records)} record(s) loaded")

    def search_records(self):
        term = self.search_var.get().strip()
        if not term:
            self.load_records()
            return

        records = self.app.search_records(term)
        for item in self.tree.get_children():
            self.tree.delete(item)

        for record in records:
            self.tree.insert(
                "",
                "end",
                values=(
                    record["id"],
                    record["full_name"],
                    record["phone_number"],
                    record["person_type"],
                    record["department_or_host"],
                    record["purpose"],
                    record["visit_date"],
                    record["check_in_time"],
                    record["check_out_time"],
                    record["remarks"],
                ),
            )

        self.count_var.set(f"Total records: {len(records)}")
        visitors, interns = self.app.get_person_type_counts()
        self.type_count_var.set(f"Visitors: {visitors} | Interns: {interns}")
        self.today_count_var.set(f"Today: {self.app.get_today_count()}")
        self.status_var.set(f"{len(records)} matching record(s) found")

    def load_today_records(self):
        records = self.app.get_today_records()
        for item in self.tree.get_children():
            self.tree.delete(item)

        for record in records:
            self.tree.insert(
                "",
                "end",
                values=(
                    record["id"],
                    record["full_name"],
                    record["phone_number"],
                    record["person_type"],
                    record["department_or_host"],
                    record["purpose"],
                    record["visit_date"],
                    record["check_in_time"],
                    record["check_out_time"],
                    record["remarks"],
                ),
            )

        self.count_var.set(f"Today's records: {len(records)}")
        visitors, interns = self.app.get_person_type_counts()
        self.type_count_var.set(f"Visitors: {visitors} | Interns: {interns}")
        self.today_count_var.set(f"Today: {self.app.get_today_count()}")
        self.status_var.set(f"{len(records)} today's record(s) shown")

    def update_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select a record first.")
            return

        item = selected[0]
        values = self.tree.item(item, "values")
        self.app.selected_id = values[0]
        self.app.is_editing = True
        self.mode_var.set("Mode: Edit Existing")

        self.entries["full_name"].delete(0, tk.END)
        self.entries["full_name"].insert(0, values[1])

        self.entries["phone_number"].delete(0, tk.END)
        self.entries["phone_number"].insert(0, values[2])

        self.entries["person_type"].set(values[3])

        self.entries["department_or_host"].delete(0, tk.END)
        self.entries["department_or_host"].insert(0, values[4])

        self.entries["purpose"].delete(0, tk.END)
        self.entries["purpose"].insert(0, values[5])

        self.entries["visit_date"].delete(0, tk.END)
        self.entries["visit_date"].insert(0, values[6])

        self.entries["check_in_time"].delete(0, tk.END)
        self.entries["check_in_time"].insert(0, values[7])

        self.entries["check_out_time"].delete(0, tk.END)
        self.entries["check_out_time"].insert(0, values[8])

        self.entries["remarks"].delete(0, tk.END)
        self.entries["remarks"].insert(0, values[9])

        self.status_var.set("Edit mode active. Click Save Entry to update the selected record.")
        messagebox.showinfo("Edit Mode", "Record loaded into the form. Click Save Entry to update it.")

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select a record first.")
            return

        item = selected[0]
        record_id = self.tree.item(item, "values")[0]
        confirm = messagebox.askyesno("Confirm Delete", "Delete this record?")
        if confirm:
            self.app.delete_record(record_id)
            self.load_records()
            self.status_var.set("Record deleted successfully.")
            messagebox.showinfo("Success", "Record deleted successfully.")

    def clear_selection(self):
        self.tree.selection_remove(*self.tree.selection())
        self.status_var.set("Selection cleared.")

    def clear_all_records(self):
        confirm = messagebox.askyesno("Confirm Clear All", "Delete all records? This cannot be undone.")
        if not confirm:
            return

        self.app.delete_all_records()
        self.load_records()
        self.status_var.set("All records cleared.")
        messagebox.showinfo("Clear All", "All records have been deleted.")

    def export_records(self):
        records = self.app.get_all_records()
        if not records:
            messagebox.showinfo("Export", "There are no records to export.")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile="smartgate_records.txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )
        if not file_path:
            return

        try:
            with open(file_path, "w", encoding="utf-8") as file_handle:
                file_handle.write("SmartGate Entry Records\n")
                file_handle.write("=" * 40 + "\n")
                for record in records:
                    file_handle.write(f"ID: {record['id']}\n")
                    file_handle.write(f"Name: {record['full_name']}\n")
                    file_handle.write(f"Phone: {record['phone_number']}\n")
                    file_handle.write(f"Type: {record['person_type']}\n")
                    file_handle.write(f"Department/Host: {record['department_or_host']}\n")
                    file_handle.write(f"Purpose: {record['purpose']}\n")
                    file_handle.write(f"Visit Date: {record['visit_date']}\n")
                    file_handle.write(f"Check-in: {record['check_in_time']}\n")
                    file_handle.write(f"Check-out: {record['check_out_time']}\n")
                    file_handle.write(f"Remarks: {record['remarks']}\n")
                    file_handle.write("\n")

            self.status_var.set(f"Exported {len(records)} record(s) to file")
            messagebox.showinfo("Export Complete", f"Records exported to:\n{file_path}")
        except Exception as exc:
            messagebox.showerror("Export Error", f"Could not export records.\n{exc}")
