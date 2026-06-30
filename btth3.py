from fastapi import FastAPI

app = FastAPI()


books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True,
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False,
    },
    {
        "id": 3,
        "title": "Database Design",
        "author": "Le Van C",
        "category": "database",
        "year": 2020,
        "is_available": True,
    },
    {
        "id": 4,
        "title": "Network Basic",
        "author": "Pham Van D",
        "category": "network",
        "year": 2019,
        "is_available": False,
    },
    {
        "id": 5,
        "title": "Python Advanced",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2023,
        "is_available": True,
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Tran Thi B",
        "category": "web",
        "year": 2024,
        "is_available": True,
    },
]


@app.get("/books/statistics")
def books_statistics():
    total_books = len(books)
    available_books = sum([1 for value in books if value["is_available"] == True])
    borrowed_books = total_books - available_books

    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books,
    }


@app.get("/books/categories")
def books_categorys():
    categorys = list(set(value["category"] for value in books))
    return {"categorys": categorys}


@app.get("/books/latest")
def book_latest():
    if not books:
        return {"message": "No books available"}

    return max([value['year'] for value in books])