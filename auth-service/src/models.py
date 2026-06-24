from pydantic import BaseModel


class TokenValidationRequest(BaseModel):
    authorization: str


class TokenValidationResponse(BaseModel):
    valid: bool
    subject: str | None = None
    message: str
