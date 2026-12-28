"""Application operations for wishlists."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.wishlist import Wishlist
from app.schemas.wishlist import WishlistCreate


def create_wishlist(session: Session, data: WishlistCreate) -> Wishlist:
    """Persist and return one wishlist."""
    wishlist = Wishlist(name=data.name)
    session.add(wishlist)
    session.commit()
    session.refresh(wishlist)
    return wishlist


def list_wishlists(session: Session) -> list[Wishlist]:
    """Return wishlists in stable creation order."""
    return list(session.scalars(select(Wishlist).order_by(Wishlist.id)))