import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("300x300")

status = False   # Will only become True if password is strong

label = tk.Label(root, text="Sign up", font=("arial", 20))
label.pack(pady=20)

# ---------- FUNCTIONS ----------
def password_strength(password):
    """Check password strength and return category."""
    if len(password) < 6:
        return "Weak"
    elif len(password) < 10:
        return "Medium"
    elif not any(char.isdigit() for char in password):
        return "Medium"
    elif not any(char.isupper() for char in password):
        return "Medium"
    elif not any(char in "!@#$%^&*()-_+=" for char in password):
        return "Medium"
    else:
        return "Strong"

def password_verifier():
    global status
    password = password_entry.get()
    strength = password_strength(password)

    if strength == "Strong":
        status = True
    else:
        status = False

    messagebox.showinfo("Password Check", f"Password Strength: {strength}")

def submitLogin():
    global status
    username = username_entry.get()

    if status:   # Only allow login if password was strong
        messagebox.showinfo("Login Status", f"✅ Successfully Logged In as {username}")
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Login Failed", "❌ Your password is not strong enough!\nCheck strength first.")
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)

# ---------- UI ----------
username_entry = tk.Entry(root, width=30)
username_entry.pack(pady=10)

password_entry = tk.Entry(root, show="*", width=30)
password_entry.pack(pady=10)

check_button = tk.Button(root, text="Check Strength", command=password_verifier)
check_button.pack(pady=10)

submit_button = tk.Button(root, text="Submit", command=submitLogin)
submit_button.pack(pady=10)

root.mainloop()
