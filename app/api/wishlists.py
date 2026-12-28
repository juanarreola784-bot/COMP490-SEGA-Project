"""HTTP routes for wishlist operations."""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.wishlist import WishlistCreate, WishlistRead
from app.services.wishlists import create_wishlist, list_wishlists

router = APIRouter(prefix="/wishlists", tags=["wishlists"])


@router.post("", response_model=WishlistRead, status_code=status.HTTP_201_CREATED)
def post_wishlist(
    payload: WishlistCreate,
    session: Session = Depends(get_db),
) -> WishlistRead:
    """Create a wishlist with a nonempty name."""
    return create_wishlist(session, payload)


@router.get("", response_model=list[WishlistRead])
def get_wishlists(session: Session = Depends(get_db)) -> list[WishlistRead]:
    """Return all stored wishlists."""
    return list_wishlists(session)