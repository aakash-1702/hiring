from fastapi import FastAPI , Query , HTTPException
from model_book import Book ,  ResponseModel_Book
from books_data import books



app = FastAPI()


# want to get all the books
# if no category is provided then return all the books otherwise simply return the books of that category
@app.get("/books" , response_model = ResponseModel_Book)
def get_books():
    return ResponseModel_Book(message = "Books fetched successfully",statusCode = 200 ,  data = books)





