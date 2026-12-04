from pydantic import BaseModel

class Book(BaseModel):
    title : str
    author : str
    category : str
    price : float


class ResponseModel_Book(BaseModel):
    message : str = "Success"
    statusCode : int = 200
    data : list[Book] = []
    

