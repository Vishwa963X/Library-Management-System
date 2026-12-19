"""Library Management System - Terminal based (Python + SQLite)
Run:  python main.py
"""
from datetime import date
import database as db
from subjects import BRANCHES, SAMPLE_BOOKS


def line(char="-", n=96):
    print(char * n)


def ask_int(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            return int(value)
        print("Please sirf number daalein.")


def choose_from_list(title, options, counts=None):
    """Numbered list dikhata hai, user number chunta hai, chuna hua option return karta hai."""
    print(f"\n--- {title} ---")
    for i, opt in enumerate(options, 1):
        extra = f"  ({counts[opt]} books)" if counts and opt in counts else ""
        print(f" {i:>2}. {opt}{extra}")
    print("  0. Cancel")
    while True:
        n = ask_int("Apna number chunein: ")
        if n == 0:
            return None
        if 1 <= n <= len(options):
            return options[n - 1]
        print("Is range ka number daalein.")


def pick_branch_and_subject(show_counts=False):
    branch = choose_from_list("B.Tech Branch", list(BRANCHES.keys()))
    if branch is None:
        return None, None
    counts = db.get_subject_counts(branch) if show_counts else None
    subject = choose_from_list(f"{branch} - Subjects", BRANCHES[branch], counts)
    return (branch, subject) if subject else (None, None)


def show_books(books):
    if not books:
        print("Koi book nahi mili.")
        return
    line()
    print(f"{'ID':<4}{'Title':<30}{'Author':<18}{'ISBN':<9}{'Subject':<26}{'Avail':<6}")
    line()
    for b in books:
        print(f"{b['id']:<4}{b['title'][:28]:<30}{b['author'][:16]:<18}{b['isbn']:<9}"
              f"{(b['subject'] or '')[:24]:<26}{b['available']}/{b['copies']}")
    line()


def show_members(members):
    if not members:
        print("Koi member nahi mila.")
        return
    line()
    print(f"{'ID':<4}{'Name':<24}{'Phone':<16}{'Email':<30}")
    line()
    for m in members:
        print(f"{m['id']:<4}{m['name']:<24}{(m['phone'] or ''):<16}{(m['email'] or ''):<30}")
    line()


def add_book():
    branch, subject = pick_branch_and_subject()
    if not subject:
        print("Book add cancel ho gayi.")
        return
    print(f"\nChuna gaya: {branch} -> {subject}")
    title = input("Book ka title: ").strip()
    author = input("Author: ").strip()
    isbn = input("ISBN: ").strip()
    copies = ask_int("Copies: ")
    if not (title and author and isbn):
        print("Title, author aur ISBN zaroori hain.")
        return
    print(db.add_book(title, author, isbn, max(copies, 1), branch, subject)[1])


def books_by_subject():
    branch, subject = pick_branch_and_subject(show_counts=True)
    if not subject:
        return
    print(f"\n{branch} -> {subject}")
    show_books(db.get_books_by_subject(branch, subject))


def add_member():
    name = input("Member ka naam: ").strip()
    if not name:
        print("Naam zaroori hai.")
        return
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    mid = db.add_member(name, phone, email)
    print(f"Member add ho gaya. Member ID = {mid}")


def show_issued():
    rows = db.get_issued_books()
    if not rows:
        print("Abhi koi book issue nahi hai.")
        return
    line()
    print(f"{'BookID':<8}{'Title':<30}{'MemID':<7}{'Member':<16}{'Due':<12}{'Status'}")
    line()
    today = date.today()
    for r in rows:
        overdue = (today - date.fromisoformat(r["due_date"])).days
        status = f"OVERDUE {overdue}d" if overdue > 0 else "On time"
        print(f"{r['book_id']:<8}{r['title'][:28]:<30}{r['member_id']:<7}"
              f"{r['name'][:14]:<16}{r['due_date']:<12}{status}")
    line()


def load_samples():
    added = sum(1 for b in SAMPLE_BOOKS if db.add_book(*b)[0])
    print(f"{added} sample books load ho gayi." if added
          else "Sample books pehle se load hain.")


MENU = """
========= LIBRARY MANAGEMENT SYSTEM =========
  1. Book add karein (subject chunke)
  2. Saari books dekhein
  3. Subject ke hisaab se books dekhein
  4. Book search karein
  5. Book delete karein
  6. Member add karein
  7. Saare members dekhein
  8. Book issue karein
  9. Book return karein
 10. Issued books dekhein
 11. Sample books load karein
  0. Exit
"""


def main():
    db.init_db()
    while True:
        print(MENU)
        choice = input("Apna option chunein: ").strip()
        print()
        if choice == "1":
            add_book()
        elif choice == "2":
            show_books(db.get_all_books())
        elif choice == "3":
            books_by_subject()
        elif choice == "4":
            show_books(db.search_books(input("Title / Author / ISBN / Subject: ").strip()))
        elif choice == "5":
            print(db.delete_book(ask_int("Delete karne wali Book ID: "))[1])
        elif choice == "6":
            add_member()
        elif choice == "7":
            show_members(db.get_all_members())
        elif choice == "8":
            print(db.issue_book(ask_int("Book ID: "), ask_int("Member ID: "))[1])
        elif choice == "9":
            print(db.return_book(ask_int("Book ID: "), ask_int("Member ID: "))[1])
        elif choice == "10":
            show_issued()
        elif choice == "11":
            load_samples()
        elif choice == "0":
            print("Dhanyavaad! Program band ho raha hai.")
            break
        else:
            print("Galat option, dobara try karein.")


if __name__ == "__main__":
    main()
