def validate_bearer_token(authorization: str) -> dict:
    if not authorization:
        return {
            "valid": False,
            "subject": None,
            "message": "authorization header missing"
        }

    if not authorization.startswith("Bearer "):
        return {
            "valid": False,
            "subject": None,
            "message": "invalid authorization header format"
        }

    token = authorization.replace("Bearer ", "", 1).strip()

    if token == "":
        return {
            "valid": False,
            "subject": None,
            "message": "empty bearer token"
        }

    if token == "expired-token":
        return {
            "valid": False,
            "subject": None,
            "message": "token expired"
        }

    if token == "valid-token":
        return {
            "valid": True,
            "subject": "demo-user",
            "message": "token validated successfully"
        }

    return {
        "valid": False,
        "subject": None,
        "message": "invalid token"
    }
