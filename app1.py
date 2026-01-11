import tkinter as tk
from datetime import datetime, date
import os
import csv

FILE_NAME = "log.csv"

def save_log():
    now = datetime.now()
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S")])
    status_label.config(text="今日の操作記録：入力済み")

def days_since_last():
    if not os.path.exists(FILE_NAME):
        return None
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))
        if not rows:
            return None
        last_date = datetime.strptime(rows[-1][0], "%Y-%m-%d").date()
        return (date.today() - last_date).days

root = tk.Tk()
root.title("生活見守りアプリ")
root.geometry("400x300")

title = tk.Label(root, text="生活見守りアプリ", font=("Arial", 20))
title.pack(pady=10)

status_label = tk.Label(root, text="今日の操作記録：未入力", font=("Arial", 14))
status_label.pack(pady=10)

btn = tk.Button(
    root,
    text="元気です！",
    font=("Arial", 24),
    bg="lightgreen",
    width=10,
    height=2,
    command=save_log
)
btn.pack(pady=20)

days = days_since_last()
if days is not None and days >= 2:
    warning = tk.Label(
        root,
        text=f"⚠ {days}日間操作がありません",
        font=("Arial", 14),
        fg="red"
    )
    warning.pack()

root.mainloop()
