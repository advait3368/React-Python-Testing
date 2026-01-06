from pydantic import BaseModel

class Bike(BaseModel):
    id: int
    model: str
    type: str
    price: float
    year: int

    class Config:
        from_attributes = True