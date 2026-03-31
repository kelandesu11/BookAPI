from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from dependencies import get_current_user, get_db
from schemas import BookCreate, BookResponse
from services.books import create_book, list_books

router = APIRouter(prefix='/books', tags=['books'])


@router.post('/', response_model=BookResponse)
async def create_book_endpoint(
    payload: BookCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[dict, Depends(get_current_user)],
):
    return await create_book(db=db, payload=payload)


@router.get('/', response_model=list[BookResponse])
async def list_books_endpoint(db: Annotated[AsyncSession, Depends(get_db)]):
    return await list_books(db=db)
