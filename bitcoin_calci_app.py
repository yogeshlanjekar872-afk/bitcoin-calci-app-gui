
from tkinter import *
import requests

root = Tk()
root.title("Bitcoin Price Calculator")
root.geometry("800x550+300+30")
root.resizable(False, False)
root.configure(bg="#EAF3F8")

f = ("Arial", 22)
fh = ("Arial", 30, "bold")

# Main frame
frame = Frame(root, bg="white", padx=40, pady=30)
frame.pack(expand=True)


# Header
lab_header = Label(
    frame,
    text="Bitcoin Price Calculator",
    font=fh,
    bg="white",
    fg="#163A5F"
)
lab_header.grid(row=0, column=0, columnspan=2, pady=25)


# Bitcoin quantity
lab_noc = Label(
    frame,
    text="Enter Number of Bitcoins",
    font=f,
    bg="white",
    fg="#34495E"
)
lab_noc.grid(row=1, column=0, padx=15, pady=20, sticky="w")

ent_noc = Entry(
    frame,
    font=f,
    width=15,
    bg="#F1F6FA",
    fg="#222222",
    relief="solid",
    bd=1
)
ent_noc.grid(row=1, column=1, padx=15, pady=20)


# Find Bitcoin value
def find():
    try:
        noc = float(ent_noc.get())
    except ValueError:
        lab_msg.configure(
            text="Please enter a valid number",
            fg="red"
        )
        return

    if noc <= 0:
        lab_msg.configure(
            text="Number of Bitcoins must be greater than zero",
            fg="red"
        )
        return

    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=inr"

        res = requests.get(url, timeout=10)

        if res.status_code == 200:
            data = res.json()
            RATE = data["bitcoin"]["inr"]

            amt = noc * RATE

            msg = "Estimated Value = ₹" + str(round(amt, 2))
            lab_msg.configure(text=msg, fg="#16803C")

        else:
            msg = "API issue: Status code " + str(res.status_code)
            lab_msg.configure(text=msg, fg="red")

    except Exception as e:
        msg = "Issue: " + str(e)
        lab_msg.configure(text=msg, fg="red")


# Button
btn_find = Button(
    frame,
    text="Find Bitcoin Value",
    font=f,
    command=find,
    bg="#2878B5",
    fg="white",
    activebackground="#163A5F",
    activeforeground="white",
    relief="flat",
    padx=20,
    pady=8,
    cursor="hand2"
)
btn_find.grid(row=2, column=0, columnspan=2, pady=25)


# Result
lab_msg = Label(
    frame,
    text="",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="#16803C",
    wraplength=550
)
lab_msg.grid(row=3, column=0, columnspan=2, pady=20)


root.mainloop()
