import database
import tkinter as tk
from tkinter import ttk

connection = database.connect()
database.create_tables(connection)

root = tk.Tk()
root.title("Game Library")
root.geometry("800x650")

#  COLORS
BG_COLOR = "#1e1e1e"
FG_COLOR = "#ffffff"
HIGHLIGHT = "#333333"
ACCENT = "#00ff99"
BUTTON_GREEN = "#336633"
BUTTON_RED = "#993333"

root.configure(bg=BG_COLOR)

#  SIDEBAR
sidebar = tk.Frame(root, bg=HIGHLIGHT, width=200)
sidebar.grid(row=0, column=0, rowspan=3, sticky="ns")
tk.Label(sidebar, text="Games", bg=HIGHLIGHT, fg=FG_COLOR, font=("Helvetica", 14, "bold")).pack(pady=(20, 10))

#  CONTENT FRAME
content_frame = tk.Frame(root, bg=BG_COLOR)
content_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
root.grid_columnconfigure(1, weight=1)
root.grid_rowconfigure(0, weight=1)

#  CLEAR FRAME FUNCTION
def clear_content():
    for widget in content_frame.winfo_children():
        widget.destroy()

# ADD NEW GAME
def show_add_game():
    clear_content()
    tk.Label(content_frame, text="Add New Game", bg=BG_COLOR, fg=FG_COLOR, font=("Helvetica", 18, "bold")).pack(pady=10)

    tk.Label(content_frame, text="Title:", bg=BG_COLOR, fg=FG_COLOR).pack()
    title_entry = tk.Entry(content_frame)
    title_entry.pack(pady=5)

    tk.Label(content_frame, text="Platform:", bg=BG_COLOR, fg=FG_COLOR).pack()
    platform_entry = tk.Entry(content_frame)
    platform_entry.pack(pady=5)

    tk.Label(content_frame, text="Rating (0/100):", bg=BG_COLOR, fg=FG_COLOR).pack()
    rating_entry = tk.Entry(content_frame)
    rating_entry.pack(pady=5)

    result_label = tk.Label(content_frame, text="", bg=BG_COLOR, fg=FG_COLOR)
    result_label.pack()

    def add_new_game():
        title = title_entry.get()
        platform = platform_entry.get()
        rating = rating_entry.get()

        if not rating.isdigit():
            result_label.config(text="Rating must be a number!", fg="red")
            return

        database.add_game(connection, title, platform, int(rating))
        result_label.config(text="Game added successfully!", fg=ACCENT)
        title_entry.delete(0, tk.END)
        platform_entry.delete(0, tk.END)
        rating_entry.delete(0, tk.END)

    tk.Button(content_frame, text="Add Game", bg=BUTTON_GREEN, fg="white", command=add_new_game).pack(pady=10)

#  SHOW ALL GAMES
def show_all_games():
    clear_content()

    tk.Label(content_frame, text="Game Library",
             bg=BG_COLOR, fg=FG_COLOR,
             font=("Helvetica", 18, "bold")).pack(pady=10)

    sort_frame = tk.Frame(content_frame, bg=BG_COLOR)
    sort_frame.pack(pady=5)

    tk.Label(sort_frame, text="Sort by:",
             bg=BG_COLOR, fg=FG_COLOR).pack(side="left")

    sort_option = tk.StringVar(value="id")
    ttk.Combobox(sort_frame,
                 textvariable=sort_option,
                 values=["id", "title", "rating"],
                 state="readonly").pack(side="left", padx=5)

    order_option = tk.StringVar(value="ASC")
    ttk.Combobox(sort_frame,
                 textvariable=order_option,
                 values=["ASC", "DESC"],
                 state="readonly").pack(side="left", padx=5)

    result_frame = tk.Frame(content_frame, bg=BG_COLOR)
    result_frame.pack(pady=10)

    def refresh():
        for widget in result_frame.winfo_children():
            widget.destroy()

        games = database.get_all_games_sorted(
            connection,
            sort_option.get(),
            order_option.get()
        )

        if not games:
            tk.Label(
                result_frame,
                text="No games found.",
                bg=BG_COLOR,
                fg="red"
            ).pack()
            return

        for game in games:
            tk.Label(
                result_frame,
                text=f"{game[0]}. {game[1]} ({game[2]} - {game[3]}/100)",
                bg=BG_COLOR,
                fg=FG_COLOR
            ).pack(anchor="w")

    tk.Button(
        sort_frame,
        text="Apply",
        command=refresh,
        bg=BUTTON_GREEN,
        fg="white"
    ).pack(side="left", padx=5)

    refresh()


#  FIND GAME BY TITLE
def show_find_by_title():
    clear_content()
    tk.Label(content_frame, text="Find Game by Title", bg=BG_COLOR, fg=FG_COLOR, font=("Helvetica", 18, "bold")).pack(pady=10)

    tk.Label(content_frame, text="Enter Title:", bg=BG_COLOR, fg=FG_COLOR).pack()
    title_entry = tk.Entry(content_frame)
    title_entry.pack(pady=5)

    result_frame = tk.Frame(content_frame, bg=BG_COLOR)
    result_frame.pack(pady=10)

    def search():
        for widget in result_frame.winfo_children():
            widget.destroy()

        games = database.get_games_by_title(connection, title_entry.get())

        for game in games:
            tk.Label(result_frame, text=f"{game[1]} ({game[2]} - {game[3]}/100)", bg=BG_COLOR, fg=FG_COLOR).pack(anchor="w")

        if not games:
            tk.Label(result_frame, text="No games found", bg=BG_COLOR, fg="red").pack()
            return

    tk.Button(content_frame, text="Search", bg=BUTTON_GREEN, fg="white", command=search).pack(pady=10)

# SHOW HIGHEST RATED
def show_by_highest_rated():
    clear_content()
    tk.Label(content_frame, text="Find Highest Rated Version", bg=BG_COLOR, fg=FG_COLOR, font=("Helvetica", 18, "bold")).pack(pady=10)

    tk.Label(content_frame, text="Enter Title:", bg=BG_COLOR, fg=FG_COLOR).pack()
    title_entry = tk.Entry(content_frame)
    title_entry.pack(pady=5)

    result_frame = tk.Frame(content_frame, bg=BG_COLOR)
    result_frame.pack(pady=10)

    def search():
        for widget in result_frame.winfo_children():
            widget.destroy()

        game = database.get_top_rated_version(connection, title_entry.get())
        if game:
            tk.Label(result_frame, text=f"{game[1]} ({game[2]} - {game[3]}/100)", bg=BG_COLOR, fg=FG_COLOR).pack(anchor="w")
        else:
            tk.Label(result_frame, text="No games found", bg=BG_COLOR, fg="red").pack()

    tk.Button(content_frame, text="Search", bg=BUTTON_GREEN, fg="white", command=search).pack(pady=10)

#  DELETE BY TITLE
def delete_game_by_title():
    clear_content()

    tk.Label(content_frame, text="Delete Game by Title", bg=BG_COLOR, fg=FG_COLOR, font=("Helvetica", 18, "bold")).pack(pady=10)
    tk.Label(content_frame, text="Enter Title:", bg=BG_COLOR, fg=FG_COLOR).pack()
    title_entry = tk.Entry(content_frame)
    title_entry.pack(pady=5)

    result_label = tk.Label(content_frame, text="", bg=BG_COLOR, fg=FG_COLOR)
    result_label.pack(pady=10)

    def delete():
        title = title_entry.get()
        deleted = database.delete_game_by_title(connection, title)
        if deleted:
            result_label.config(text=f"Deleted {deleted} game(s)!", fg=ACCENT)
        else:
            result_label.config(text="No game found with that title.", fg="red")

    tk.Button(content_frame, text="Delete", bg=BUTTON_RED, fg="white", command=delete).pack(pady=10)

# DELETE BY ID
def delete_by_id():
    clear_content()

    tk.Label(content_frame, text="Delete Game by ID", bg=BG_COLOR, fg=FG_COLOR, font=("Helvetica", 18, "bold")).pack(pady=10)
    tk.Label(content_frame, text="Enter Game ID:", bg=BG_COLOR, fg=FG_COLOR).pack()
    id_entry = tk.Entry(content_frame)
    id_entry.pack(pady=5)

    result_label = tk.Label(content_frame, text="", bg=BG_COLOR, fg=FG_COLOR)
    result_label.pack(pady=10)

    def delete():
        try:
            game_id = int(id_entry.get())
            deleted = database.delete_game_by_id(connection, game_id)
            if deleted:
                result_label.config(text=f"Deleted game with ID {game_id}!", fg=ACCENT)
            else:
                result_label.config(text="No game found with that ID.", fg="red")
        except ValueError:
            result_label.config(text="Please enter a valid number!", fg="red")

    tk.Button(content_frame, text="Delete", bg=BUTTON_RED, fg="white", command=delete).pack(pady=10)

def show_settings():
    clear_content()

    tk.Label(content_frame, text="Settings", bg=BG_COLOR, fg=FG_COLOR, font=("Helvetica", 18, "bold")).pack(pady=10)

    def auto_add():
        sample_games = [
            ("GTA V", "PS5", 99),
            ("ASTRO BOT", "PS5", 100),
            ("Minecraft", "PC", 95),
            ("Fortnite", "PC", 90)
        ]

        for game in sample_games:
            database.add_game(connection, game[0], game[1], game[2])

        tk.Label(content_frame, text="Sample Games Added!",
            bg=BG_COLOR,
            fg=ACCENT
        ).pack()

    def backup_csv():
        import csv
        from datetime import datetime

        games = database.get_all_games(connection)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"backup_{timestamp}.csv"

        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Title", "Platform", "Rating"])
            writer.writerows(games)

        tk.Label(content_frame,
                text="Backup file created.",
                bg=BG_COLOR,
                fg=ACCENT).pack()

    tk.Button(content_frame,
            text="Auto Add Samples",
            bg=BUTTON_GREEN,
            fg="white",
            command=auto_add).pack(pady=10)

    tk.Button(content_frame,
            text="Backup Database to CSV",
            bg=BUTTON_GREEN,
            fg="white",
            command=backup_csv).pack(pady=10)

#ALL SIDEBAR BUTTONS
tk.Button(sidebar,
          text="Add New Game",
          bg=HIGHLIGHT,
          fg=FG_COLOR,
          relief="flat",
          command=show_add_game).pack(fill="x", pady=2, padx=10)

tk.Button(sidebar,
          text="See All Games",
          bg=HIGHLIGHT,
          fg=FG_COLOR,
          relief="flat",
          command=show_all_games).pack(fill="x", pady=2, padx=10)

tk.Button(sidebar,
          text="Find by Title",
          bg=HIGHLIGHT,
          fg=FG_COLOR,
          relief="flat",
          command=show_find_by_title).pack(fill="x", pady=2, padx=10)

tk.Button(sidebar,
          text="Find Game By Rating",
          bg=HIGHLIGHT,
          fg=FG_COLOR,
          relief="flat",
          command=show_by_highest_rated).pack(fill="x", pady=2, padx=10)

tk.Button(sidebar,
          text="Delete Game by Title",
          bg=HIGHLIGHT,
          fg=FG_COLOR,
          relief="flat",
          command=delete_game_by_title).pack(fill="x", pady=2, padx=10)

tk.Button(sidebar,
          text="Delete Game by ID",
          bg=HIGHLIGHT,
          fg=FG_COLOR,
          relief="flat",
          command=delete_by_id).pack(fill="x", pady=2, padx=10)

tk.Button(sidebar, text="Settings", bg=HIGHLIGHT, fg=FG_COLOR, relief="flat", command=show_settings).pack(fill="x", pady=2, padx=10)

show_add_game()
root.mainloop()