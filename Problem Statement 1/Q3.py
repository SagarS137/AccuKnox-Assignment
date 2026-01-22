"""
CSV Data Import to a Database: Write a Python script that reads data from a CSV file
containing user information (e.g., name, email) and inserts it into a SQLite database.
"""

import sqlite3
import csv

csv_file = 'user_data.csv'
db_file = 'user_database.db'

def dummy_csv():
    data = [
        ['Amy Santiago', 'amy@example.com', '25'],
        ['Bob Smith', 'bob@example.com', '30'],
        ['Chuck Brown', 'chuck@example.com', '35']
    ]

    with open(csv_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(data)
    print(f"File '{csv_file}' created successfully.")


def csv_to_db():
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT, age INTEGER)''')

    try:
        with open(csv_file, 'r') as f:
            reader = csv.reader(f)
            insert_query = "INSERT INTO users (name, email, age) VALUES (?, ?, ?)"
            cursor.executemany(insert_query, reader)

        conn.commit()
        print("Data imported into Database successfully.")

    except FileNotFoundError:
        print(f"Error: The file {csv_file} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

    print("\nVerifying Database Content")
    cursor.execute("SELECT * FROM users")
    all_rows = cursor.fetchall()
    for row in all_rows:
        print(row)

    conn.close()


if __name__ == "__main__":
    dummy_csv()
    csv_to_db()
