import sqlite3
import os

con = sqlite3.connect("./data.db")
cursor = con.cursor()
cursor.execute("PRAGMA foreign_keys = ON;")

def clean(): os.system("cls" if os.name == "nt" else "clear")

def create_tables():
    cursor.execute("CREATE TABLE IF NOT EXISTS Book_table(BookID INTEGER PRIMARY KEY AUTOINCREMENT, BookName VARCHAR(50),AuthorID INT, CONSTRAINT FK_Author FOREIGN KEY(AuthorID) REFERENCES Author_table(AuthorID));")
    cursor.execute("CREATE TABLE IF NOT EXISTS Author_table(AuthorID INTEGER PRIMARY KEY AUTOINCREMENT, LastName VARCHAR(50),FirstName VARCHAR(50), Country VARCHAR(50), UNIQUE(FirstName,LastName));")

def reset_tables():
    cursor.execute("SELECT name FROM sqlite_master WHERE type = 'table';")
    tables = cursor.fetchall()
    
    for i in tables:
        try:
            cursor.execute(f"DROP TABLE {i[0]};")
        except sqlite3.OperationalError as a:
            print("Falha ao dropar:", a,"\nmas pode ter resetado")

    create_tables()

def author_values():
    print("Set info of Author\n")

    while True:
        author_first_name = input("What is the author's first name?\n").strip().lower()
        author_last_name = input("What is the author's last name?\n").strip().lower()

        cursor.execute("SELECT AuthorID FROM Author_table WHERE FirstName = ? and LastName = ? ;",(author_first_name,author_last_name))
        author_row = cursor.fetchone()

        if not author_row == None:
            clean()
            print("Error: Exists author")
            continue
        break

    author_country = input("What is the author's country?\n").strip().lower()
    clean()
    cursor.execute("INSERT INTO Author_table (LastName,FirstName,Country) VALUES(?,?,?);",(author_last_name,author_first_name,author_country))

    con.commit()   

def book_values():
    while True:

        current_book_name = input("What is the name of the book?\n").strip().lower()
        author_first_name = input("What is the author's first name?\n").strip().lower()
        author_last_name = input("What is the author's last name?\n").strip().lower()

        cursor.execute("SELECT AuthorID FROM Author_table WHERE FirstName = ? and LastName = ?;",(author_first_name,author_last_name))

        author_id = cursor.fetchone()

        if author_id is None:
            clean()
            print("Error: Author does not exists")
            continue
        
        author_id = author_id[0]

        cursor.execute("SELECT BookName FROM Book_table;")
        books_name = [row[0].lower() for row in cursor.fetchall()]


        if current_book_name in books_name:
            cursor.execute("SELECT AuthorID FROM Book_table WHERE BookName = ?;",(current_book_name,))
            fk_author_id = cursor.fetchone()[0]

            if fk_author_id == author_id:
                clean()
                print("Erro: Exists book")
                continue
            else:
                break
        break

    cursor.execute("INSERT INTO book_table (BookName,AuthorID) VALUES(?,?);",(current_book_name,author_id))
    con.commit()
        
    
if __name__ == "__main__":
    clean()
    #reset_tables()
    #author_values()
    #book_values()
    con.close()