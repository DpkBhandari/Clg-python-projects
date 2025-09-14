import tkinter as tk
from tkinter import messagebox


WORK_MIN = 25 * 60      # 25 min
SHORT_BREAK = 5 * 60    # 5 min
LONG_BREAK = 15 * 60    # 15 min
cycle_count = 0
timer_running = False
timer_id = None


# Countdown Function

def countdown(time_left):
    global timer_id, timer_running
    minutes = time_left // 60
    seconds = time_left % 60
    timer_label.config(text=f"{minutes:02d}:{seconds:02d}")

    if time_left > 0 and timer_running:
        timer_id = root.after(1000, countdown, time_left - 1)
    elif time_left == 0:
        next_session()

# -----------------------------
# Session Logic
# -----------------------------
def next_session():
    global cycle_count
    cycle_count += 1
    if cycle_count % 8 == 0:
        messagebox.showinfo("Long Break", "Take a long break! 15 minutes")
        countdown(LONG_BREAK)
    elif cycle_count % 2 == 0:
        messagebox.showinfo("Short Break", "Take a short break! 5 minutes")
        countdown(SHORT_BREAK)
    else:
        messagebox.showinfo("Work Session", "Start your 25-minute work session")
        countdown(WORK_MIN)

# -----------------------------
# Button Functions
# -----------------------------
def start_timer():
    global timer_running
    if not timer_running:
        timer_running = True
        next_session()

def pause_timer():
    global timer_running, timer_id
    timer_running = False
    if timer_id:
        root.after_cancel(timer_id)
        timer_id = None

def reset_timer():
    global timer_running, cycle_count, timer_id
    timer_running = False
    if timer_id:
        root.after_cancel(timer_id)
        timer_id = None
    cycle_count = 0
    timer_label.config(text="25:00")

# -----------------------------
# GUI Setup
# -----------------------------
root = tk.Tk()
root.title("FocusTime / Pomodoro Timer")
root.geometry("400x200")

timer_label = tk.Label(root, text="25:00", font=("arial", 48))
timer_label.pack(pady=20)

button_frame = tk.Frame(root)
button_frame.pack()

start_button = tk.Button(button_frame, text="Start", width=10, command=start_timer)
start_button.pack(side="left", padx=5)

pause_button = tk.Button(button_frame, text="Pause", width=10, command=pause_timer)
pause_button.pack(side="left", padx=5)

reset_button = tk.Button(button_frame, text="Reset", width=10, command=reset_timer)
reset_button.pack(side="left", padx=5)

root.mainloop()
