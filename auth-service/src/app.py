from fastapi import FastAPI
from models import TokenValidationRequest, TokenValidationResponse
from jwt_utils import validate_bearer_token

app = FastAPI(title="auth-service")


@app.get("/health")
def health():
    return {
        "service": "auth-service",
        "status": "healthy"
    }


@app.post("/validate", response_model=TokenValidationResponse)
def validate_token(request: TokenValidationRequest):
    result = validate_bearer_token(request.authorization)

    return TokenValidationResponse(
        valid=result["valid"],
        subject=result["subject"],
        message=result["message"]
    )
