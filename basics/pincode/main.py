from fastapi import FastAPI , Query
from fastapi.responses import JSONResponse
from data import PINCODE_DATA
from exceptions import PincodeNotFoundException, InvalidPincodeFormatException , pincode_not_found_handler , invalid_pincode_format_exception_handler
from models import PincodeRequest , PincodeResponse , BulkRequest , BulkResponse , PincodeData


app = FastAPI()
app.add_exception_handler(PincodeNotFoundException, pincode_not_found_handler)
app.add_exception_handler(InvalidPincodeFormatException, invalid_pincode_format_exception_handler)


@app.get("/")
def root():
    return JSONResponse(
        status_code=200,
        content={
            "message" : "Application working fine"
        }
    )
    
@app.get("/pincode" , response_model = PincodeResponse | BulkResponse)
def get_pincode_data(pincode : str | None = Query(None  , description="if pincode then check and give that data , if None then send all data")):
    if pincode is None:
        valid_pincodes = []
        for pincode , pincode_data in PINCODE_DATA.items():
            valid_pincodes.append(PincodeData(
                success = True,
                status_code = 200,  
                message = "Pincode data",
                data = pincode_data
            ))
        return BulkResponse(
            success = True,
            status_code = 200,
            message = "All pincode data",
            valid_pincodes = valid_pincodes,
            invalid_pincodes = None,
            valid_count = len(PINCODE_DATA),
            invalid_count = 0
        )
    # checking if the pincode is valid or not 
    if len(pincode) != 6 or not pincode.isdigit():
        raise InvalidPincodeFormatException(pincode , "Pincode must be a 6-digit number")
    
    #checking if the pincode is present or not
    if pincode not in PINCODE_DATA:
        raise PincodeNotFoundException(pincode)
    
    pincode_data = PINCODE_DATA[pincode]
    return PincodeResponse(
        success = True,
        status_code = 200,
        message = "Pincode data",
        data = [PincodeData(**pincode_data)]
    )



    
