import tkinter as tk
from tkinter import messagebox
import json

# ─── SAVE FUNCTION ─────────────────────
def save_data():
    with open("movies.json", "w") as f:
        json.dump(movies, f)

# ─── UPDATE LIST ───────────────────────
def update_list():
    listbox.delete(0, tk.END)
    for title, info in movies.items():
        listbox.insert(tk.END, f"{title} | {info['status']} | {info['rating']}")

# ─── ADD / UPDATE MOVIE ────────────────
def add_movie():
    title = entry_title.get().strip()
    rating = entry_rating.get().strip()
    status = var_status.get()

    if not title:
        messagebox.showwarning("Error", "Please enter a movie title!")
        return

    if not rating:
        rating = "No rating"

    movies[title] = {"status": status, "rating": rating}
    
    save_data()
    update_list()

    # Clear inputs after adding
    entry_title.delete(0, tk.END)
    entry_rating.delete(0, tk.END)
    var_status.set("Unwatched")

# ─── DELETE MOVIE ──────────────────────
def delete_movie():
    if not listbox.curselection():
        messagebox.showwarning("Error", "Select a movie first!")
        return

    selected_text = listbox.get(listbox.curselection())
    title = selected_text.split(" | ")[0]

    del movies[title]
    save_data()
    update_list()

# ─── LOAD DATA ─────────────────────────
try:
    with open("movies.json", "r") as f:
        movies = json.load(f)
except:
    movies = {}

# ─── GUI ───────────────────────────────
root = tk.Tk()
root.title("Digital Watchlist and Rating System")
root.geometry("670x400")

tk.Label(root, text="Movie Title:").pack()
entry_title = tk.Entry(root)
entry_title.pack()

tk.Label(root, text="Status:").pack()
var_status = tk.StringVar(value="Unwatched")
tk.OptionMenu(root, var_status, "Unwatched", "Watched").pack()

tk.Label(root, text="Rating:").pack()
entry_rating = tk.Entry(root)
entry_rating.pack()

tk.Button(root, text="Add / Update", command=add_movie).pack(pady=5)

listbox = tk.Listbox(root, width=80)
listbox.pack(pady=10)

tk.Button(root, text="Delete Selected", command=delete_movie).pack()

update_list()
root.mainloop()