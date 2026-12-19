"""Database layer: SQLite tables aur saare queries yahan hain."""
import sqlite3
from datetime import date, timedelta

DB_NAME = "library.db"
LOAN_DAYS = 14        # kitne din ke liye book milti hai
FINE_PER_DAY = 5      # late hone par per day fine (Rs.)


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            isbn TEXT UNIQUE NOT NULL,
            copies INTEGER NOT NULL DEFAULT 1,
            available INTEGER NOT NULL DEFAULT 1,
            branch TEXT DEFAULT 'General',
            subject TEXT DEFAULT 'General'
        );
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT
        );
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER NOT NULL,
            member_id INTEGER NOT NULL,
            issue_date TEXT NOT NULL,
            due_date TEXT NOT NULL,
            return_date TEXT,
            fine INTEGER DEFAULT 0,
            FOREIGN KEY (book_id) REFERENCES books(id),
            FOREIGN KEY (member_id) REFERENCES members(id)
        );
        """)
        # Purani library.db me branch/subject column na ho to add kar do
        cols = [r["name"] for r in conn.execute("PRAGMA table_info(books)")]
        if "branch" not in cols:
            conn.execute("ALTER TABLE books ADD COLUMN branch TEXT DEFAULT 'General'")
        if "subject" not in cols:
            conn.execute("ALTER TABLE books ADD COLUMN subject TEXT DEFAULT 'General'")


# ---------- Books ----------
def add_book(title, author, isbn, copies, branch="General", subject="General"):
    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO books (title, author, isbn, copies, available, branch, subject) "
                "VALUES (?,?,?,?,?,?,?)",
                (title, author, isbn, copies, copies, branch, subject))
        return True, "Book add ho gayi."
    except sqlite3.IntegrityError:
        return False, "Is ISBN ki book pehle se maujood hai."


def get_all_books():
    with get_connection() as conn:
        return conn.execute("SELECT * FROM books ORDER BY id").fetchall()


def search_books(keyword):
    like = f"%{keyword}%"
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM books WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ? "
            "OR subject LIKE ?", (like, like, like, like)).fetchall()


def get_books_by_subject(branch, subject):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM books WHERE branch=? AND subject=? ORDER BY title",
            (branch, subject)).fetchall()


def get_subject_counts(branch):
    """Branch ke har subject me kitni books hain -> {subject: count}"""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT subject, COUNT(*) AS c FROM books WHERE branch=? GROUP BY subject",
            (branch,)).fetchall()
    return {r["subject"]: r["c"] for r in rows}


def delete_book(book_id):
    with get_connection() as conn:
        issued = conn.execute(
            "SELECT COUNT(*) FROM transactions WHERE book_id=? AND return_date IS NULL",
            (book_id,)).fetchone()[0]
        if issued:
            return False, "Ye book abhi issue hai, delete nahi ho sakti."
        cur = conn.execute("DELETE FROM books WHERE id=?", (book_id,))
        return (cur.rowcount > 0,
                "Book delete ho gayi." if cur.rowcount else "Book ID nahi mili.")


# ---------- Members ----------
def add_member(name, phone, email):
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO members (name, phone, email) VALUES (?,?,?)",
            (name, phone, email))
        return cur.lastrowid


def get_all_members():
    with get_connection() as conn:
        return conn.execute("SELECT * FROM members ORDER BY id").fetchall()


# ---------- Issue / Return ----------
def issue_book(book_id, member_id):
    with get_connection() as conn:
        book = conn.execute("SELECT * FROM books WHERE id=?", (book_id,)).fetchone()
        member = conn.execute("SELECT * FROM members WHERE id=?", (member_id,)).fetchone()
        if not book:
            return False, "Book ID galat hai."
        if not member:
            return False, "Member ID galat hai."
        if book["available"] < 1:
            return False, "Is book ki koi copy available nahi hai."
        today = date.today()
        due = today + timedelta(days=LOAN_DAYS)
        conn.execute(
            "INSERT INTO transactions (book_id, member_id, issue_date, due_date) VALUES (?,?,?,?)",
            (book_id, member_id, today.isoformat(), due.isoformat()))
        conn.execute("UPDATE books SET available = available - 1 WHERE id=?", (book_id,))
        return True, f"'{book['title']}' {member['name']} ko issue hui. Due date: {due}"


def return_book(book_id, member_id):
    with get_connection() as conn:
        t = conn.execute(
            "SELECT * FROM transactions WHERE book_id=? AND member_id=? AND return_date IS NULL",
            (book_id, member_id)).fetchone()
        if not t:
            return False, "Is member ke naam par ye book issue nahi hai."
        today = date.today()
        due = date.fromisoformat(t["due_date"])
        late_days = max((today - due).days, 0)
        fine = late_days * FINE_PER_DAY
        conn.execute("UPDATE transactions SET return_date=?, fine=? WHERE id=?",
                     (today.isoformat(), fine, t["id"]))
        conn.execute("UPDATE books SET available = available + 1 WHERE id=?", (book_id,))
        msg = "Book return ho gayi."
        if fine:
            msg += f" {late_days} din late -> Fine: Rs.{fine}"
        return True, msg


def get_issued_books():
    with get_connection() as conn:
        return conn.execute("""
            SELECT t.id, b.id AS book_id, b.title, m.id AS member_id, m.name,
                   t.issue_date, t.due_date
            FROM transactions t
            JOIN books b ON b.id = t.book_id
            JOIN members m ON m.id = t.member_id
            WHERE t.return_date IS NULL
            ORDER BY t.due_date""").fetchall()
