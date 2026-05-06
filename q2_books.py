import requests
import csv

URL = "https://anapioficeandfire.com/api/books"

response = requests.get(URL)

if response.status_code == 200:
    books = response.json()

    books_dictionary = {}

    for book in books:
        book_name = book.get("name")

        books_dictionary[book_name] = [
            book.get("numberOfPages"),
            book.get("released"),
            book.get("isbn"),
            book.get("publisher")
        ]

    # Create CSV file
    with open("books.csv", "w", newline="", encoding="utf-8") as csv_file:

        writer = csv.writer(csv_file)

        writer.writerow([
            "Book Name",
            "Pages",
            "Release Date",
            "ISBN",
            "Publisher"
        ])

        for name, details in books_dictionary.items():
            writer.writerow([name] + details)

    print("CSV file created successfully")

else:
    print("Failed to fetch data")