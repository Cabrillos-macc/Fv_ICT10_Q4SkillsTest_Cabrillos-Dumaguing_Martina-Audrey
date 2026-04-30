import numpy as np
import matplotlib.pyplot as plt
from pyscript import display
from js import document
from pyscript import window

#This is the data that represent the attendance for the week.
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
absences = np.array([1, 0, 7, 4, 9])

#This stores / keeps a 'title' and provides a shared structure.
class Tracker:
    def __init__(self, title):
        self.title = title

#This class function inherits from 'tracker' which allows it to get the 'title' attribute.
class AttendanceTracker(Tracker):
    def __init__(self, title, data):
        super().__init__(title)
        self.data = data

#This allows the flexibility of the chart to change according to what the user inputs.
    def update(self, index, value):
        self.data[index] = value

#This returns the current attendance chart.
    def get_data(self):
        return self.data

#This allows 'tracker' to store attendance data, update it, and return it.
tracker = AttendanceTracker("Attendance Tracker", absences)

#This allows the graph to refresh after every new data to avoid a stack of results.
def create_chart(days, values):
    document.getElementById("chart").innerHTML = ""

    fig, ax = plt.subplots(figsize=(7, 5)) #This helps determine the size of the chart.
    ax.plot(days, values, marker='o', color='#81bbbe', linewidth=2, markersize=7)

#This helps organize the chart labels/titles. Color is added for styling purposes:)  
    ax.set_title("Weekly Attendance (Absences)", fontsize=13, color='#2d5d60', pad=12)
    ax.set_xlabel("Day", color='#3d6e71')
    ax.set_ylabel("Number of Absences", color='#3d6e71')
    ax.grid(True, linestyle='--', alpha=0.4, color='#c8e8ea')

    ax.tick_params(colors='#4a7a7d')
    for spine in ax.spines.values():
        spine.set_edgecolor('#e2ecee')

    fig.patch.set_facecolor('white')
    ax.set_facecolor('#f7faff')

#This sends the figure to the html file with the id 'chart'.
    display(fig, target="chart")

#This function only runs when the user interacts with the page.
def update_chart(event=None):
    day = document.getElementById("day").value
    value = int(document.getElementById("absences").value)

    index = DAYS.index(day)
    tracker.update(index, value)

    create_chart(DAYS, tracker.get_data())

window.update_chart = update_chart

#shows the initial chart and updates according to what is being inputed in the data.
create_chart(DAYS, tracker.get_data())



