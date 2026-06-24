import uuid


class MockPaymentGateway:
    def __init__(self, timeout_seconds: int = 5, retry_count: int = 2):
        self.timeout_seconds = timeout_seconds
        self.retry_count = retry_count

    def authorize(self, order_id: str, amount: float, payment_token: str):
        if not payment_token:
            return {
                "status": "failed",
                "transaction_id": None,
                "message": "payment token missing or null"
            }

        if amount <= 0:
            return {
                "status": "failed",
                "transaction_id": None,
                "message": "invalid payment amount"
            }

        transaction_id = f"txn-{uuid.uuid4().hex[:10]}"
        return {
            "status": "authorized",
            "transaction_id": transaction_id,
            "message": "payment authorized successfully"
        }
