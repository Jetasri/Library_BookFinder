def linear_search(books, book_id):
    for id, name in books:
        if id == book_id:
            return name
    return "Book not found"
library = [
    (101, "Wings of fire"),
    (102, "To Kill a Mockingbird"),
    (103, "Atomic habits"),
    (104, "Pride and Prejudice"),
    (105, "Moby Dick")
]
search_id = 103
result = linear_search(library, search_id)
print(f"Book ID {search_id}: {result}")
