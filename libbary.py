import tkinter as tk
from tkinter import ttk, messagebox

# ---------- BOOK ----------
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


# ---------- LIBRARY ----------
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        self.books.append(Book(title, author))


# ---------- APP ----------
class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ultimate Library System")
        self.root.geometry("1000x600")
        self.root.config(bg="#121212")

        self.lib = Library()

        # Sample Data
        self.lib.add_book("Python", "ABC")
        self.lib.add_book("OOP", "XYZ")
        self.lib.add_book("AI", "John")

        # TITLE
        tk.Label(root, text="📚 Ultimate Library",
                 font=("Arial", 24, "bold"),
                 bg="#121212", fg="white").pack(pady=10)

        # SEARCH BAR
        search_frame = tk.Frame(root, bg="#121212")
        search_frame.pack()

        tk.Label(search_frame, text="Search:",
                 bg="#121212", fg="white").pack(side="left")

        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left", padx=10)

        tk.Button(search_frame, text="Go", command=self.search).pack(side="left")

        # TABLE STYLE
        style = ttk.Style()
        style.theme_use("default")

        style.configure("Treeview",
                        background="#1e1e1e",
                        foreground="white",
                        rowheight=30,
                        fieldbackground="#1e1e1e")

        style.map("Treeview", background=[("selected", "#4CAF50")])

        # TABLE
        self.tree = ttk.Treeview(root,
                                 columns=("Title", "Author", "Status"),
                                 show="headings")

        for col in ("Title", "Author", "Status"):
            self.tree.heading(col, text=col)

        self.tree.pack(pady=20, fill="both", expand=True)

        # BUTTONS
        btn_frame = tk.Frame(root, bg="#121212")
        btn_frame.pack(pady=10)

        def btn(text, cmd):
            return tk.Button(btn_frame, text=text,
                             font=("Arial", 11, "bold"),
                             bg="#4CAF50", fg="white",
                             activebackground="#45a049",
                             bd=0, padx=15, pady=8,
                             command=cmd)

        btn("Borrow", self.borrow).grid(row=0, column=0, padx=10)
        btn("Return", self.return_book).grid(row=0, column=1, padx=10)
        btn("Add Book", self.add_book_popup).grid(row=0, column=2, padx=10)
        btn("Refresh", self.load_table).grid(row=0, column=3, padx=10)

        self.load_table()

    # ---------- FUNCTIONS ----------
    def load_table(self, data=None):
        for row in self.tree.get_children():
            self.tree.delete(row)

        books = data if data else self.lib.books

        for book in books:
            status = "Available" if book.available else "Not Available"
            self.tree.insert("", "end",
                             values=(book.title, book.author, status))

    def borrow(self):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, "values")
            for book in self.lib.books:
                if book.title == values[0] and book.available:
                    book.available = False
                    messagebox.showinfo("Success", "Book Borrowed!")
                    break
        self.load_table()

    def return_book(self):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, "values")
            for book in self.lib.books:
                if book.title == values[0]:
                    book.available = True
                    messagebox.showinfo("Success", "Book Returned!")
                    break
        self.load_table()

    def search(self):
        text = self.search_entry.get().lower()
        filtered = [b for b in self.lib.books if text in b.title.lower()]
        self.load_table(filtered)

    def add_book_popup(self):
        win = tk.Toplevel(self.root)
        win.title("Add Book")
        win.geometry("300x200")

        tk.Label(win, text="Title").pack()
        title_entry = tk.Entry(win)
        title_entry.pack()

        tk.Label(win, text="Author").pack()
        author_entry = tk.Entry(win)
        author_entry.pack()

        def add():
            title = title_entry.get()
            author = author_entry.get()
            if title and author:
                self.lib.add_book(title, author)
                self.load_table()
                win.destroy()

        tk.Button(win, text="Add", command=add).pack(pady=10)


# RUN
root = tk.Tk()
app = LibraryApp(root)
root.mainloop()
