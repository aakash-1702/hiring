from pydantic import BaseModel , field_validator



class PincodeData(BaseModel):
    pincode : str
    city : str
    district : str
    state : str
    country :  str

class PincodeRequest(BaseModel):
    pincode : str
    
    @field_validator("pincode")
    @classmethod
    def validate_pincode(cls , v):
        if not v.isdigit() or len(v) != 6:
            raise ValueError("Pincode must be a 6-digit number")
        return v

class BulkRequest(BaseModel):
    pincodes : list[str]
    
    @field_validator("pincodes")
    @classmethod
    def validate_pincodes(cls , v):
        for pincode in v:
            if not pincode.isdigit() or len(pincode) != 6:
                raise ValueError(f"Pincode must be a 6-digit number: {pincode}")
        return v

class PincodeResponse(BaseModel):
    success : bool
    status_code : int
    message : str
    data : list[PincodeData] | None = None
    
   

class BulkResponse(BaseModel):
    success : bool
    status_code : int
    message : str
    valid_pincodes : list[PincodeData] | None = None
    valid_count : int
    invalid_pincodes : list[str] | None = None
    invalid_count : int
    

    