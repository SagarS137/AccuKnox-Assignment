"""
API Data Retrieval and Storage: You are tasked with fetching data from an external REST API,
storing it in a local SQLite database, and displaying the retrieved data. The API provides
a list of books in JSON format with attributes like title, author, and publication year.
"""

import requests
import sqlite3

def fetch_books():
    valid_genres = ["thriller", "horror", "fantasy", "science fiction", "romance", "humour"]
    print("Choose a genre: thriller, horror, fantasy, science fiction, romance, humour")
    genre = input("Choose a genre: ").strip().lower()

    while genre not in valid_genres:
        print("Invalid choice. Please try again.")
        genre = input("Choose a genre: ").strip().lower()

    url = f"https://openlibrary.org/subjects/{genre}.json?limit=5"

    response = requests.get(url)
    data = response.json()
    book_list = []

    if response.status_code == 200:

        for books in data['works']:
            genre = genre
            title = books['title']
            author = books['authors'][0]['name']
            published = books['first_publish_year']
            book_list.append((genre, title, author, published))

        print(book_list)
        return book_list

    else:
        print("failed to fetch data")
        return []

def save_books_to_db(book_list):
    db_file = 'my_books.db'
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS book_records(id INTEGER PRIMARY KEY, genre TEXT, title TEXT, author TEXT, published TEXT)""")
    cursor.executemany( """INSERT INTO book_records (genre, title, author, published) VALUES ( ?, ?, ?, ?)""",book_list)
    conn.commit()
    conn.close()
    print("Data saved successfully")



my_books = fetch_books()
if my_books:
    save_books_to_db(my_books)


