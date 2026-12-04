from fastapi import FastAPI , Query , HTTPException
from model_book import Book ,  ResponseModel_Book
from books_data import books



app = FastAPI()


# want to get all the books
# if no category is provided then return all the books otherwise simply return the books of that category
@app.get("/books" , response_model = ResponseModel_Book)
def get_books(category : str | None = Query(None , description = "Filtering books by category , if none then give all books")):
    if category is None:
        return ResponseModel_Book(message = "Books fetched successfully",statusCode = 200 , data = books)
    
    filtered_books = []
    for book in books :
        if book["category"].lower() == category.lower():
            filtered_books.append(book)
    
    if len(filtered_books) == 0:
        raise HTTPException(status_code = 404 , detail = f"No books found in the category '{category}'")
    
    return ResponseModel_Book(message = "Books fetched successfully",statusCode = 200 , data = filtered_books)


  





