import tkinter as tk
from datetime import date
from database import init_db, add_entry, get_all_entries, search_entries, update_entry, delete_entry, delete_all_entries, get_today_count, get_entries_for_date, get_person_type_counts
from ui import SmartGateUI


class SmartGateApp:
    def __init__(self):
        self.root = tk.Tk()
        self.is_editing = False
        self.selected_id = None
        init_db()
        self.ui = SmartGateUI(self.root, self)

    def run(self):
        self.root.mainloop()

    def add_record(self, data):
        add_entry(data)

    def get_all_records(self):
        return get_all_entries()

    def search_records(self, term):
        return search_entries(term)

    def update_record(self, record_id, data):
        update_entry(record_id, data)

    def delete_record(self, record_id):
        delete_entry(record_id)

    def delete_all_records(self):
        delete_all_entries()

    def get_today_count(self):
        return get_today_count(date.today().strftime("%Y-%m-%d"))

    def get_today_records(self):
        return get_entries_for_date(date.today().strftime("%Y-%m-%d"))

    def get_person_type_counts(self):
        return get_person_type_counts()


if __name__ == "__main__":
    app = SmartGateApp()
    app.run()
