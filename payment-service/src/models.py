from pydantic import BaseModel, Field
from typing import Optional


class PaymentRequest(BaseModel):
    order_id: str = Field(..., description="Unique order identifier")
    amount: float = Field(..., gt=0, description="Payment amount")
    currency: str = Field(default="USD", description="Currency code")
    payment_token: Optional[str] = Field(default=None, description="Tokenized payment reference")


class PaymentResponse(BaseModel):
    order_id: str
    status: str
    transaction_id: Optional[str] = None
    message: str
