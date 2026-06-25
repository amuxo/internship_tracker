import src.keywords as keywords
import src.storage as storage
import src.tracker as tracker
import json
# from tkinter import *
# from tkinter import ttk

# storage.test()
# window = Tk()
# window.title("Job Tracker")
# window.geometry("800x600")
# frm = ttk.Frame(window, padding=10)
# frm.grid()
# ttk.Label(frm, text="Job Tracker", font=("Arial", 24    )).grid(column=0, row=0, columnspan=2)
# ttk.Button(frm, text="Add Job").grid(column=0, row=1)
# ttk.Button(frm, text="View Jobs").grid(column=0, row=2)
# ttk.Button(frm, text="Filter Jobs").grid(column=0, row=3)
# ttk.Button(frm, text="Save and Exit").grid(column=0, row=4)
# window.mainloop()

# message users
messages = [
    "*Add* Job",
    "*View* Jobs",
    "*Filter* Jobs",
    "Save and *Exit*"
]
for message in messages:
    print(message)

#load jobs from storage
jobs = storage.load_jobs()

#Get user input and call functions based on input
running = True
while running:
    try:
        command = input("\nEnter a *keyword* command: ").lower()

        if command == "add":
            company = input("Enter company name:")
            role = input("Enter role:")
            location = input("Enter location:")
            status = input("Enter status:")
            notes = input("Enter notes (optional, enter for none):")
            tracker.add_job(jobs, company, role, location, status, notes)
        elif command == "view":
            tracker.list_jobs(jobs)
        elif command == "filter":
            status = input("Enter status to filter by (or press Enter to skip): ")
            location = input("Enter location to filter by (or press Enter to skip): ")
            filtered_jobs = tracker.filter_jobs(jobs, status if status else None, location if location else None)
            tracker.list_jobs(filtered_jobs)
        elif command == "exit":
            storage.save_jobs(jobs)
            running = False
        else:
            print("Command not recognized. Try again.")
    except KeyboardInterrupt:
        print("\nInterrupted by user")
        storage.save_jobs(jobs)
        running = False