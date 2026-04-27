import tkinter as tk
import webbrowser
from tkinter import filedialog, messagebox, ttk

from logic.di2_commands import run_command
from logic.parser import parse_stash


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Dead Island 2 Save Editor GUI 1.0")
        self.root.geometry("900x600")

        self.save_path = tk.StringVar()
        self.selected_id = None

        top = tk.Frame(root)
        top.pack(pady=10, fill="x")

        tk.Entry(top, textvariable=self.save_path).pack(side="left", fill="x", expand=True, padx=5)
        tk.Button(top, text="Select Save", command=self.browse_file).pack(side="left")

        btns = tk.Frame(root)
        btns.pack(pady=5)

        tk.Button(btns, text="Refresh", command=self.list_stash).pack(side="left", padx=5)
        tk.Button(btns, text="Show", command=self.show_item).pack(side="left", padx=5)
        tk.Button(btns, text="Clone", command=self.clone_item).pack(side="left", padx=5)
        tk.Button(btns, text="Remove", command=self.remove_item).pack(side="left", padx=5)
        tk.Button(btns, text="Set Count", command=self.set_count).pack(side="left", padx=5)
        tk.Button(btns, text="About", command=self.show_about).pack(side="left", padx=5)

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

    def list_stash(self):
        if not self.save_path.get():
            messagebox.showerror("Error", "Select a save file")
            return

        output = run_command(self.save_path.get(), ["stash", "ls"])
        items = parse_stash(output)

        self.tree.delete(*self.tree.get_children())

        for item_id, item_type in items:
            self.tree.insert("", "end", values=(item_id, item_type))

    def on_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, "values")
            self.selected_id = values[0]

    def show_item(self):
        if not self.selected_id:
            return

        output = run_command(self.save_path.get(), ["stash", "show", self.selected_id])

        self.output.delete(1.0, tk.END)
        self.output.insert(tk.END, output)

    def clone_item(self):
        if not self.selected_id:
            return

        run_command(self.save_path.get(), ["stash", "clone", self.selected_id])
        self.list_stash()

    def remove_item(self):
        if not self.selected_id:
            return

        run_command(self.save_path.get(), ["stash", "rm", self.selected_id])
        self.list_stash()

    def set_count(self):
        if not self.selected_id:
            return

        count = self.count_entry.get()

        run_command(self.save_path.get(), [
            "stash", "edit",
            "--item", self.selected_id,
            "--count", count
        ])

        self.list_stash()
        
    def show_about(self):

        text = (
            "Dead Island 2 Save Editor GUI 1.0\n"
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