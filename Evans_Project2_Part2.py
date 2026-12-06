# Import libraries
from tkinter import *
from PIL import Image, ImageTk
import pandas as pd

# GUI setup
window = Tk()
window.title("CCSU Mobile App")
window.geometry("500x700")
window.resizable(width=False, height=False)
window.configure(background="light blue")

# Load and display logo
try:
    image = Image.open("logo1.png")
    image = image.resize((100, 100), Image.Resampling.LANCZOS)
    logo_image = ImageTk.PhotoImage(image)
    logo_label = Label(window, image=logo_image, bg="light blue")
    logo_label.place(x=10, y=10)
except Exception as e:
    print("Logo Error:", e) # I had trouble with the AttributeError ANTIALIAS, so I replaced it

# This part of the code has issues. Removing it makes the program run.
# Make white background transparent
# image = image.convert("RGBA")
# data_img = image.getdata()
# newData = []

# for item in data:
    #     if item[:3] == (255, 255, 255):
    #         newData.append((255, 255, 255, 0))
    #     else:
#         newData.append(item)

# image.putdata(newData)
# image.save("transparent.png")
# logo = Image.open("transparent.png")
# logo = ImageTk.PhotoImage(logo)
# logoLabel = Label(window,image=logo1,bg="light blue")
# logoLabel.place(x=10, y=10)

# Read CSV file data
data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")

# Output label
output_label = Label(window,text="",justify="left",anchor="nw",bg="light blue",font=("Arial", 10),width=80,height=25)
output_label.place(x=90, y=220)

# Button functions
def calendar():
    try:
        calendar_data = data["CalendarDate"].dropna()
        output_label.config(text=calendar_data.to_string(index=False),bg="light blue")
    except:
        output_label.config(text="CalendarDate Column Not Found")

def buildings():
    try:
        building_data = data["Buildings"].dropna()
        output_label.config(text=building_data.to_string(index=False),bg="light blue")
    except:
        output_label.config(text="Buildings Column Not Found")

def faculty():
    try:
        faculty_data = data["FacultyName"].dropna()
        output_label.config(text=faculty_data.to_string(index=False),bg="light blue")
    except:
        output_label.config(text="FacultyName Column Not Found")

# New functions
def school_business():
    majors = """
    School of Business Departments:
    - Accounting
    - Finance
    - Management & Organization
    - Marketing
    - Management Information Systems (MIS)
    - Business Analytics
    """
    output_label.config(text=majors, bg="light blue")


def mis_department():
    courses = """
    MIS Department Core Courses:
    - Intro to MIS
    - Database Management
    - Systems Analysis & Design
    - Business Analytics / Data Visualization
    - Network & Information Security
    - Project Management
    - Python for Business Applications
    """
    output_label.config(text=courses, bg="light blue")

# Buttons
calendar_btn = Button(window, text="Calendar", command=calendar, fg="white", bg="dark blue", width=10)
calendar_btn.place(x=50, y=110)

building_btn = Button(window, text="Buildings", command=buildings, fg="white", bg="dark blue", width=10)
building_btn.place(x=150, y=110)

faculty_btn = Button(window, text="Faculty", command=faculty, fg="white", bg="dark blue", width=10)
faculty_btn.place(x=250, y=110)

business_btn = Button(window, text="School of Business", command=school_business, fg="white", bg="dark blue", width=18)
business_btn.place(x=40, y=150)

mis_btn = Button(window, text="MIS Department", command=mis_department, fg="white", bg="dark blue", width=15)
mis_btn.place(x=240, y=150)

# Run program
window.mainloop()