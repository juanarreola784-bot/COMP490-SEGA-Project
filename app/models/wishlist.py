"""Wishlist persistence model."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Wishlist(Base):
    """A named grouping for potential purchases."""

    __tablename__ = "wishlists"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)