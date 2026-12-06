# CCSU Academic Calendar
A program for CCSU with the following instructions.

Part One
1. Create a Python application for CCSU. This application has a GUI. The GUI should have logo on it. Students must use either logo1 or logo2 by downloading them in their computer (save it in the same directory as your project). This logo should be somewhere at the top of the GUI (rather than it occupying the full GUI – if it is in center or full of the GUI, any labels value we want to present may not be visible. See the screenshot).
Also, this GUI should not allow people to expand/resize. You can choose the size that you think fits the best. The color of the GUI should be blue or light blue. The title of the GUI should be “CCSU Mobile App”.
It’s okay to have a few discrepancies such as color of the background or size of the GUI and so forth while answering this question.

2. Now, create three buttons that will perform three activities. First button (name it as “Calendar”) will give you information about calendar data from one of the columns given in the called “CCSU_Fall_2026_Academic_Calendar” (download this file in your computer and save it in the same directory as your project; your code must use this CSV file). Second button (name it as “Buildings”) will give you information about building numbers data from one of the columns given in the same file. Third button (name it as “Faculty”) will give you information about calendar data from one of the columns given in the same CSV file.
When clicked on those buttons, they will give/present respective output (also known as labels) to the users. These buttons should be of light green color (something to that effect). The button should be placed horizontally to each other (and not vertically).
The labels/output that shows up should not layover on top of each other – meaning, when the output of button one is displayed on the GUI, and we want to show the output from button 2, only the output from button 2 should be displayed (without displaying any output from button 1 and so forth). Also, the labels/output should appear clearly without buttons or logo distracting them.
Also, keep in mind that if your GUI doesn’t show all the output (and cuts of certain values), you are required to adjust the size of your GUI. Since I am not using Mac, I cannot change the button background color…Sorry…
Use the code below as a starter and refine it to get the output above Before you run the code below, you will need to install pandas (used to manipulate data from the csv file-read employee, building, and calendar information from the CSV file, Organize the data into a DataFrame (table)), and Pillow (used to manipulate the logo images like resize, make the background color transparent and many more) in PyCharm, follow these steps.

Step 1: Open the Terminal in PyCharm
1. Open your Python project in PyCharm.
2. At the bottom of the PyCharm window, click Terminal.
3. If you don't see Terminal, go to View → Tool Windows → Terminal.
Step 2: Install the libraries
In the Terminal, type: pip install pandas pillow
# run the following command from the Terminal: pip install pandas pillow
#import
from tkinter import *
from PIL import ImageTk, Image
import pandas as pd
# --------------------
# Window setup
# --------------------
window = Tk()
window.title('CCSU App')
window.geometry("500x500")
window.resizable(0, 0)
window.configure(bg='light blue')
# --------------------
# Make white in logo transparent and show it
# --------------------
img = Image.open('logo1.PNG')
# Pillow>=10 changed ANTIALIAS; this keeps it compatible
try:
img = img.resize((100, 100), Image.Resampling.LANCZOS)
except AttributeError:
img = img.resize((100, 100), Image.ANTIALIAS)
img = img.convert("RGBA")
data = img.getdata()
newData = []
for item in data:
# if pixel is white, make it transparent; else keep it
if item[:3] == (255, 255, 255):
newData.append((255, 255, 255, 0))
else:
newData.append(item)
img.putdata(newData)
img.save("transparent.png")
logo = Image.open("transparent.png")
logo = ImageTk.PhotoImage(logo)
logoLabel = Label(window, image=logo1, bg='light blue')
logoLabel.place(x=1, y=1)
# --------------------
data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")
# Label used to display results
lb = Label(window, justify="left", bg="light blue", anchor="w")
lb.place(x=130, y=150)
# --------------------
# button 1: calendar
def calender():
df = pd.DataFrame(data, columns=['CalendarDate'])
selected_rows = df[~df['CalendarDate'].isnull()]
lb.config(text=selected_rows.to_string(index=False))
lb.place(x=130, y=150)
# button 2: buildings
def building():
df = pd.DataFrame(data, columns=['Buildings'])
selected_rows = df[~df['Buildings'].isnull()]
lb.config(text=selected_rows.to_string(index=False))
lb.place(x=130, y=150)
# button 3: faculty
def faculty():
df = pd.DataFrame(data, columns=['FacultyName'])
selected_rows = df[~df['FacultyName'].isnull()]
lb.config(text=selected_rows.to_string(index=False))
lb.place(x=130, y=150)
# --------------------
button1 = Button(window, text='Calender', command=calender, bg="light green")
button1.place(x=50, y=110)
button2 = Button(window, text='Buildings', command=building, bg="light green")
button2.place(x=150, y=110)
button3 = Button(window, text='Faculty', command=faculty, bg="light green")
button3.place(x=250, y=110)
window.mainloop()

Project 2 Part Two
Enhance the previous program.
1) Refine the starter program - Now, create two additional buttons (ideally 2 lists):
- School of Business (Accounting, Finance, Management & Organization, Marketing, Management Information Systems (MIS), Business Analytics)
- MIS Department: Intro to MIS, Intro to MIS, Databases Management, Systems Analysis & Design, Business Analytics / Data Visualization, Network and Information Security, Project Management...)
2) Change the background colors to reflect what we have exactly in the output screen below. In other word, make the necessary change to get the output defined in the screenshot below. Outputs of these two buttons are below.
