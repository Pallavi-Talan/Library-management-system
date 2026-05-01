import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta

# ---------- BOOK ----------
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True
        self.borrower = ""
        self.issue_date = ""
        self.due_date = ""


# ---------- LIBRARY ----------
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        self.books.append(Book(title, author))

    def load_default_books(self):
        books_data = [
            ("Harry Potter", "J.K. Rowling"),
            ("The Alchemist", "Paulo Coelho"),
            ("Rich Dad Poor Dad", "Robert Kiyosaki"),
            ("Atomic Habits", "James Clear"),
            ("Think and Grow Rich", "Napoleon Hill"),
            ("Ikigai", "Hector Garcia"),
            ("Deep Work", "Cal Newport"),
            ("Zero to One", "Peter Thiel"),
            ("Wings of Fire", "A.P.J Abdul Kalam"),
            ("You Can Win", "Shiv Khera"),
            ("How to Win Friends", "Dale Carnegie"),
            ("The Subtle Art", "Mark Manson"),
            ("The Monk Who Sold His Ferrari", "Robin Sharma"),
            ("Rework", "Jason Fried"),
            ("The Intelligent Investor", "Benjamin Graham"),
            ("Think Like a Monk", "Jay Shetty"),
            ("Limitless", "Jim Kwik"),
            ("Make Your Bed", "William McRaven"),
            ("Outliers", "Malcolm Gladwell"),
            ("Sapiens", "Yuval Noah Harari"),
            ("Homo Deus", "Yuval Noah Harari"),
            ("21 Lessons for 21st Century", "Yuval Noah Harari"),
            ("Do It Today", "Darius Foroux"),
            ("Eat That Frog", "Brian Tracy"),
            ("Grit", "Angela Duckworth"),
            ("Mindset", "Carol Dweck"),
            ("Tools of Titans", "Tim Ferriss"),
            ("Essentialism", "Greg McKeown"),
            ("Good to Great", "Jim Collins"),
            ("Blue Ocean Strategy", "W Chan Kim"),
            ("Start Up Nation", "Dan Senor"),
            ("Elon Musk", "Ashlee Vance"),
            ("Steve Jobs", "Walter Isaacson"),
            ("The Everything Store", "Brad Stone"),
            ("Can't Hurt Me", "David Goggins"),
            ("Do Epic Shit", "Ankur Warikoo"),
            ("Drive", "Daniel Pink"),
            ("Hooked", "Nir Eyal"),
            ("Blink", "Malcolm Gladwell"),
            ("David and Goliath", "Malcolm Gladwell"),
            ("Crushing It", "Gary Vee"),
            ("The One Thing", "Gary Keller"),
            ("The Lean Startup", "Eric Ries"),
            ("Start With Why", "Simon Sinek"),
            ("The 4-Hour Workweek", "Tim Ferriss"),
            ("Psychology of Money", "Morgan Housel"),
            ("Power of Habit", "Charles Duhigg"),
            ("Who Moved My Cheese", "Spencer Johnson"),
            ("The Rudest Book Ever", "Shwetabh Gangwar")
        ]

        for title, author in books_data:
            self.add_book(title, author)


# ---------- APP ----------
class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ultimate Library System")
        self.root.geometry("1000x600")
        self.root.config(bg="#121212")

        self.lib = Library()
        self.lib.load_default_books()

        # TITLE
        tk.Label(root, text="📚 Ultimate Library",
                 font=("Arial", 24, "bold"),
                 bg="#121212", fg="white").pack(pady=10)

        # STUDENT NAME
        self.user_name = tk.StringVar()
        tk.Label(root, text="Student Name:",
                 bg="#121212", fg="white").pack()
        tk.Entry(root, textvariable=self.user_name).pack(pady=5)

        # SEARCH
        search_frame = tk.Frame(root, bg="#121212")
        search_frame.pack()

        tk.Label(search_frame, text="Search:",
                 bg="#121212", fg="white").pack(side="left")

        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left", padx=10)

        tk.Button(search_frame, text="Go", command=self.search).pack(side="left")

        # TABLE
        self.tree = ttk.Treeview(root,
            columns=("Title", "Author", "Status", "Borrower", "Due"),
            show="headings")

        for col in ("Title", "Author", "Status", "Borrower", "Due"):
            self.tree.heading(col, text=col)

        self.tree.pack(pady=20, fill="both", expand=True)

        # BUTTONS
        btn_frame = tk.Frame(root, bg="#121212")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Borrow", command=self.borrow).grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="Return", command=self.return_book).grid(row=0, column=1, padx=10)
        tk.Button(btn_frame, text="Add Book", command=self.add_book_popup).grid(row=0, column=2, padx=10)
        tk.Button(btn_frame, text="Refresh", command=self.load_table).grid(row=0, column=3, padx=10)

        self.load_table()

    # ---------- FUNCTIONS ----------
    def load_table(self, data=None):
        for row in self.tree.get_children():
            self.tree.delete(row)

        books = data if data else self.lib.books

        for book in books:
            status = "Available" if book.available else "Issued"
            borrower = book.borrower if book.borrower else "-"
            due = book.due_date if book.due_date else "-"

            self.tree.insert("", "end",
                values=(book.title, book.author, status, borrower, due))

    def borrow(self):
        name = self.user_name.get()
        if not name:
            messagebox.showerror("Error", "Enter your name first!")
            return

        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Error", "Select a book!")
            return

        values = self.tree.item(selected, "values")

        for book in self.lib.books:
            if book.title == values[0]:
                if book.available:
                    book.available = False
                    book.borrower = name

                    issue = datetime.now()
                    due = issue + timedelta(days=7)

                    book.issue_date = issue.strftime("%d-%m-%Y")
                    book.due_date = due.strftime("%d-%m-%Y")

                    messagebox.showinfo("Success", "Book Issued (7 days)")
                else:
                    messagebox.showerror("Error", "Already Issued!")
                break

        self.load_table()

    def return_book(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Error", "Select a book!")
            return

        values = self.tree.item(selected, "values")

        for book in self.lib.books:
            if book.title == values[0]:
                if not book.available:
                    today = datetime.now()
                    due = datetime.strptime(book.due_date, "%d-%m-%Y")

                    fine = 0
                    if today > due:
                        days = (today - due).days
                        fine = days * 5

                    msg = "Book Returned!"
                    if fine > 0:
                        msg += f"\nLate Fine: ₹{fine}"

                    messagebox.showinfo("Info", msg)

                    book.available = True
                    book.borrower = ""
                    book.issue_date = ""
                    book.due_date = ""
                else:
                    messagebox.showerror("Error", "Already available!")
                break

        self.load_table()

    def search(self):
        text = self.search_entry.get().lower()
        filtered = [b for b in self.lib.books
                    if text in b.title.lower() or text in b.author.lower()]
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

            if not title or not author:
                messagebox.showerror("Error", "Fill all fields!")
                return

            self.lib.add_book(title, author)
            self.load_table()
            win.destroy()

        tk.Button(win, text="Add", command=add).pack(pady=10)


# RUN
root = tk.Tk()
app = LibraryApp(root)
root.mainloop()
