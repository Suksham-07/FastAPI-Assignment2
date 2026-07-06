from fastapi import FastAPI

app = FastAPI()

books = [ {"id": 1, "title": "The Guide", "author": "R K Narayan", "genre": "Fiction", "language": "English", "available": True}, 
         {"id": 2, "title": "Wings of Fire", "author": "A P J Abdu l Kalam", "genre": "Biography", "language": "English", "available": True}, 
         {"id": 3, "title": "Python Basics", "author": "Code Tea m", "genre": "Technology", "language": "English", "availabl e": False}, 
         {"id": 4, "title": "Telugu Stories", "author": "Local Aut hor", "genre": "Fiction", "language": "Telugu", "available": True}, 
         {"id": 5, "title": "Indian History", "author": "History T eam", "genre": "History", "language": "English", "available": False}, 
         {"id": 6, "title": "Science Facts", "author": "Science Te am", "genre": "Science", "language": "Hindi", "available": True} 
        ]

@app.get('/')
def get():
    return {
        "message": "Library API is running"
    }

@app.get('/books')
def get_books():
    return books

@app.get('/books/{book_id}')
def get_books_by_book_id(book_id:int | None=None):
    for book in books:
        if book["id"]==book_id:
            return book
    return {
        "error":"book not found"
    }

@app.get('/books')
def get_books_by_genre(genre:str | None=None):
    result = []
    if genre is not None:
        for book in books:
            if book["genre"]==genre:
                result.append(book)
        return result
    
@app.get('/books')
def get_books_by_language(language:str | None=None):
    result = []
    if language is not None:
        for book in books:
            if book["language"]==language:
                result.append(book)
        return result
