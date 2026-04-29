import tkinter as tk
import webbrowser
from tkinter import filedialog, messagebox, ttk

from logic.di2_commands import run_command
from logic.parser import parse_stash
from logic.editor import (
    list_stash,
    show_item,
    clone_item,
    remove_item,
    set_count,
    set_level,
    set_rarity,
    set_durability,
    set_money,
    set_player_level
)
from logic.data_loader import load_rarities


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Dead Island 2 Save Editor GUI 1.1")
        self.root.geometry("900x600")

        self.save_path = tk.StringVar()
        self.selected_id = None

        top = tk.Frame(root)
        top.pack(pady=10, fill="x")

        tk.Entry(top, textvariable=self.save_path).pack(side="left", fill="x", expand=True, padx=5)
        tk.Button(top, text="Select Save", command=self.browse_file).pack(side="left")

        btns = tk.Frame(root)
        btns.pack(pady=5)

        tk.Button(btns, text="Refresh", command=self.list_stash_action).pack(side="left", padx=5)
        tk.Button(btns, text="Show", command=self.show_item_action).pack(side="left", padx=5)
        tk.Button(btns, text="Clone", command=self.clone_item_action).pack(side="left", padx=5)
        tk.Button(btns, text="Remove", command=self.remove_item_action).pack(side="left", padx=5)
        tk.Button(btns, text="Set Count", command=self.set_count_action).pack(side="left", padx=5)
        tk.Button(btns, text="About", command=self.show_about).pack(side="left", padx=5)
        edit_frame = tk.LabelFrame(root, text="Edit Selected Item")
        edit_frame.pack(fill="x", padx=10, pady=5)
        tk.Button(edit_frame, text="Set Level", command=self.set_level_action).pack(side="left", padx=5)
        tk.Button(edit_frame, text="Set Rarity", command=self.set_rarity_action).pack(side="left", padx=5)
        tk.Button(edit_frame, text="Set Durability", command=self.set_durability_action).pack(side="left", padx=5)

        self.level_entry = tk.Entry(edit_frame)
        self.level_entry.insert(0, "Level")
        self.level_entry.pack(side="left", padx=5)

        self.rarities, self.rarity_map = load_rarities()

        self.rarity_combo = ttk.Combobox(edit_frame, values=self.rarities, state="readonly")
        self.rarity_combo.set("Rarity")
        self.rarity_combo.pack(side="left", padx=5)

        self.durability_entry = tk.Entry(edit_frame)
        self.durability_entry.insert(0, "Durability")
        self.durability_entry.pack(side="left", padx=5)
        player_frame = tk.LabelFrame(root, text="Player")
        player_frame.pack(fill="x", padx=10, pady=5)
        self.money_entry = tk.Entry(player_frame)
        self.money_entry.insert(0, "Money")
        self.money_entry.pack(side="left", padx=5)

        self.player_level_entry = tk.Entry(player_frame)
        self.player_level_entry.insert(0, "Level")
        self.player_level_entry.pack(side="left", padx=5)

        self.tree = ttk.Treeview(root, columns=("id", "type"), show="headings")
        self.tree.heading("id", text="EntryID")
        self.tree.heading("type", text="Type")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.count_entry = tk.Entry(root)
        self.count_entry.pack()
        self.count_entry.insert(0, "Count")

        self.output = tk.Text(root, height=10)
        self.output.pack(fill="x", padx=10, pady=5)

    def browse_file(self):
        file = filedialog.askopenfilename(filetypes=[("Save files", "*.sav")])
        if file:
            self.save_path.set(file)

    def list_stash_action(self):
        if not self.save_path.get():
            messagebox.showerror("Error", "Select a save file")
            return

        output = list_stash(self.save_path.get())
        items = parse_stash(output)

        self.tree.delete(*self.tree.get_children())

        for item_id, item_type in items:
            self.tree.insert("", "end", values=(item_id, item_type))

    def on_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, "values")
            self.selected_id = values[0]

    def show_item_action(self):
        if not self.selected_id:
            return

        output = show_item(self.save_path.get(), self.selected_id)

        self.output.delete(1.0, tk.END)
        self.output.insert(tk.END, output)

    def clone_item_action(self):
        if not self.selected_id:
            return

        clone_item(self.save_path.get(), self.selected_id)
        self.list_stash_action()

    def remove_item_action(self):
        if not self.selected_id:
            return

        remove_item(self.save_path.get(), self.selected_id)
        self.list_stash_action()

    def set_count_action(self):
        if not self.selected_id:
            return

        count = self.count_entry.get()

        set_count(self.save_path.get(), self.selected_id, count)
        self.list_stash_action()
        
    def show_about(self):

        text = (
            "Dead Island 2 Save Editor GUI 1.1\n"
            "By EllisGamingTv\n\n"
            "This tool requires the official CLI by Steffen.\n\n"
            "Download it here:\n"
            "https://steffenl.com/projects/dead-island-2-save-editor/releases\n\n"
            "Instructions:\n"
            "- Extract the CLI to C:\\Editor\n"
            "- Make sure 'di2save.exe' is inside that folder\n"
            "- The 'data' folder must also be present\n"
        )

        def open_link():
            webbrowser.open("https://steffenl.com/projects/dead-island-2-save-editor/releases")

        window = tk.Toplevel(self.root)
        window.title("About")
        window.geometry("400x300")

        tk.Label(window, text=text, justify="left", wraplength=380).pack(padx=10, pady=10)

        tk.Button(window, text="Open Download Page", command=open_link).pack(pady=10)
        
    def set_level_action(self):
        if not self.selected_id:
            return

        level = self.level_entry.get()
        set_level(self.save_path.get(), self.selected_id, level)
        self.list_stash_action()
        
    def set_rarity_action(self):
        if not self.selected_id:
            return

        ui_value = self.rarity_combo.get()
        internal_value = self.rarity_map.get(ui_value)

        if not internal_value:
            return

        set_rarity(self.save_path.get(), self.selected_id, internal_value)
        self.list_stash_action()
        
    def set_durability_action(self):
        if not self.selected_id:
            return

        durability = self.durability_entry.get()
        set_durability(self.save_path.get(), self.selected_id, durability)
        self.list_stash_action()
        
    def set_money_action(self):
        amount = self.money_entry.get()

        if not amount.isdigit():
            return

        set_money(self.save_path.get(), amount)
        
    def set_player_level_action(self):
        level = self.player_level_entry.get()

        if not level.isdigit():
            return

        set_player_level(self.save_path.get(), level)