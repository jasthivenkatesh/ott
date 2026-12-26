from pydantic import BaseModel, Field, ValidationError
from typing import Literal
import json


class Product(BaseModel):
    product_id :int=Field(gt=0)
    product_name :str=Field(min_length=3)
    price: float=Field(gt=0)
    quantity: int=Field(ge=0)
    category: str
    def total_amount(self) -> float:
        return self.price*self.quantity

class SupportTicket(BaseModel):
    customer_name :str=Field(min_length=2)
    platform : str
    issue : str=Field(min_length=5)
    priority : Literal['Low','medium','high']
    summary : str
    recommended_actions: list[str]=Field(min_length=1)



class PlatformInput(BaseModel):
    platform: Literal["Android", "iOS", "Web"]