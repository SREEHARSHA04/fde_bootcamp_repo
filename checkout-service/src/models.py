from pydantic import BaseModel, Field
from typing import List, Optional


class CartItem(BaseModel):
    sku: str
    quantity: int = Field(..., gt=0)
    price: float = Field(..., gt=0)


class CheckoutRequest(BaseModel):
    order_id: str
    authorization: str
    payment_token: Optional[str] = None
    items: List[CartItem]


class CheckoutResponse(BaseModel):
    order_id: str
    status: str
    total_amount: float
    message: str
    payment_transaction_id: Optional[str] = None
