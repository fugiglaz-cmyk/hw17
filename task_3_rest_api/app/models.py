"""Pydantic schemas."""
from pydantic import BaseModel, Field


class UserInput(BaseModel):
    """User fields accepted for creation or update."""
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(min_length=3, max_length=254)
    age: int = Field(ge=0, le=120)


class UserOut(UserInput):
    """User schema including database ID."""
    id: int
