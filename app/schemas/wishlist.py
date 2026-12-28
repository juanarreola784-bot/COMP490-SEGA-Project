"""Pydantic contracts for wishlist requests and responses."""

from pydantic import BaseModel, ConfigDict, Field, field_validator


class WishlistCreate(BaseModel):
    """Input data for creating a wishlist."""

    name: str = Field(min_length=1, max_length=120)

    @field_validator("name", mode="before")
    @classmethod
    def strip_name(cls, value: object) -> object:
        """Trim names and reject values containing only whitespace."""
        if isinstance(value, str):
            value = value.strip()
            if not value:
                raise ValueError("name must not be empty")
        return value


class WishlistRead(BaseModel):
    """Public representation of a persisted wishlist."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str