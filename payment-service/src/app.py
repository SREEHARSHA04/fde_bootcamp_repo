from fastapi import FastAPI, HTTPException
from models import PaymentRequest, PaymentResponse
from gateway import MockPaymentGateway

app = FastAPI(title="payment-service")

gateway = MockPaymentGateway(timeout_seconds=5, retry_count=2)


@app.get("/health")
def health():
    return {
        "service": "payment-service",
        "status": "healthy"
    }


@app.post("/pay", response_model=PaymentResponse)
def process_payment(request: PaymentRequest):
    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="amount must be greater than zero")

    result = gateway.authorize(
        order_id=request.order_id,
        amount=request.amount,
        payment_token=request.payment_token
    )

    if result["status"] == "failed":
        raise HTTPException(status_code=400, detail=result["message"])

    return PaymentResponse(
        order_id=request.order_id,
        status=result["status"],
        transaction_id=result["transaction_id"],
        message=result["message"]
    )
