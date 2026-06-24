def validate_auth(authorization: str) -> dict:
    if not authorization:
        return {
            "valid": False,
            "message": "authorization token missing"
        }

    if authorization == "Bearer valid-token":
        return {
            "valid": True,
            "message": "token validated successfully"
        }

    if authorization == "Bearer expired-token":
        return {
            "valid": False,
            "message": "token expired"
        }

    return {
        "valid": False,
        "message": "invalid token"
    }


def process_payment(order_id: str, amount: float, payment_token: str | None) -> dict:
    if not payment_token:
        return {
            "status": "failed",
            "transaction_id": None,
            "message": "payment token missing"
        }

    return {
        "status": "authorized",
        "transaction_id": f"pay-{order_id[-6:]}",
        "message": "payment processed successfully"
    }
