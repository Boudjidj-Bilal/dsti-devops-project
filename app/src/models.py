from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, examples=["jdoe"])
    email: EmailStr = Field(..., examples=["jdoe@example.com"])
    full_name: str = Field(..., min_length=1, max_length=100, examples=["John Doe"])

class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=3, max_length=50)
    email: EmailStr | None = Field(default=None)
    full_name: str | None = Field(default=None, min_length=1, max_length=100)

class UserResponse(BaseModel):
    id: str
    username: str
    email: EmailStr
    full_name: str

class HealthResponse(BaseModel):
    status: str = Field(..., examples=["ok"])
    database: str = Field(..., examples=["connected"])
    version: str = Field(..., examples=["1.0"])