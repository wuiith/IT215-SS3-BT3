from fastapi import FastAPI
app = FastAPI(title= 'QUẢN LÝ THƯ VIỆN')

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019
    }
]




@app.get("/books/statistics")
def get_statistics():
    total_books = len(books)
    available_books = sum(1 for book in books if book["is_available"] is True)
    borrowed_books = sum(1 for book in books if book["is_available"] is False)
    
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def get_categories():
    unique_categories = list(set(book["category"] for book in books))
    return {
        "categories": unique_categories
    }

@app.get("/books/latest")
def get_latest_book():
    if not books:
        return {"message": "No books available"}
    
    latest_book = max(books, key=lambda book: book["year"])
    return latest_book