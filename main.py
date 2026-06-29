from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": True
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2036,
        "is_available": False
    }
]

#bài 1
@app.get("/health")
def get_health():
    return {
        "message": "Library API is running"
    }

@app.get("/books")
def get_books():
    return books

#bài 2
@app.get("/books/available")
def get_available_books():
    available_books = [b for b in books if b.get('is_available') == True]

    return{
        "message": available_books
    }

@app.get("/books/borrowed")
def get_borrowed_books():
    borrowed_books = [b for b in books if b.get('is_available') == False]

    return{
        "message": borrowed_books
    }

#bài 3
@app.get("/books/statistics")
def get_statistics_books():
    available_books = [b for b in books if b.get('is_available') == True]
    borrowed_books = [b for b in books if b.get('is_available') == False]

    return{
        "total_books" : len(books),
        "available_books": len(available_books),
        "borrowed_books": len(borrowed_books)
    }

@app.get("/books/categories")
def get_categories_books():
    return{
        "books_categories" : list((book['title']for book in books))
    }

@app.get("/books/latest")
def get_latest_books():
    latest_year = max(book['year'] for book in books)

    latest_books = []

    for book in books:
        if book["year"] == latest_year:
            latest_books.append(latest_year)

    return{
        "latest_books" : latest_books
    }

    