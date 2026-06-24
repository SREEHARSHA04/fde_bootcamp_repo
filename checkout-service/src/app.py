from fastapi import FastAPI, HTTPException
from models import CheckoutRequest, CheckoutResponse
from service_client import validate_auth, process_payment

app = FastAPI(title="checkout-service")

@app.get("/health")
def health():
    return {
        "service": "checkout-service",
        "status": "healthy"
    }

@app.post("/checkout", response_model=CheckoutResponse)
def checkout(request: CheckoutRequest):

    if not request.authorization:
        raise HTTPException(status_code=401, detail="authorization token missing")

    if not request.items:
        raise HTTPException(status_code=400, detail="cart items cannot be empty")

    auth_result = validate_auth(request.authorization)
    if not auth_result["valid"]:
        raise HTTPException(status_code=401, detail=auth_result["message"])

    total_amount = sum(item.quantity * item.price for item in request.items)

    payment_result = process_payment(
        order_id=request.order_id,
        amount=total_amount,
        payment_token=request.payment_token
    )

    if payment_result["status"] == "failed":
        raise HTTPException(status_code=400, detail=payment_result["message"])

    return CheckoutResponse(
        order_id=request.order_id,
        status="completed",
        total_amount=total_amount,
        message="checkout completed successfully",
        payment_transaction_id=payment_result["transaction_id"]
    )
