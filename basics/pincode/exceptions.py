from fastapi.responses import JSONResponse
from fastapi import Request


class PincodeNotFoundException(Exception):
    def __init__(self , pincode : str):
        self.pincode = pincode


class InvalidPincodeFormatException(Exception):
    def __init__(self , pincode : str , reason : str):
        self.pincode = pincode
        self.reason = reason


#handlers for these classes
async def pincode_not_found_handler(request: Request, exc: PincodeNotFoundException):
    return JSONResponse(
        status_code=404,
        content={"message": f"Pincode not found: {exc.pincode}",
                 "pincode" : exc.pincode
                 },
        
    )

async def invalid_pincode_format_exception_handler(request: Request, exc: InvalidPincodeFormatException):
    return JSONResponse(
        status_code=400,
        content={"message": f"Invalid pincode format: {exc.pincode} - {exc.reason}","pincode" : exc.pincode},
    )

