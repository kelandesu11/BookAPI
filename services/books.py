from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models import Book
from schemas import BookCreate


async def create_book(db: AsyncSession, payload: BookCreate) -> Book:
    book = Book(
        title=payload.title,
        author=payload.author,
        price=payload.price,
        stock=payload.stock,
    )
    db.add(book)
    await db.commit()
    await db.refresh(book)
    return book


async def list_books(db: AsyncSession) -> list[Book]:
    result = await db.execute(select(Book))
    return list(result.scalars().all())
