from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from models import Book, Order
from schemas import OrderCreate


async def create_order(db: AsyncSession, payload: OrderCreate) -> Order:
    result = await db.execute(select(Book).where(Book.id == payload.book_id))
    book = result.scalar_one_or_none()

    if book is None:
        raise HTTPException(status_code=404, detail='Book not found')

    if book.stock < payload.quantity:
        raise HTTPException(status_code=400, detail='Not enough stock')

    book.stock -= payload.quantity

    order = Order(
        customer_name=payload.customer_name,
        quantity=payload.quantity,
        book_id=payload.book_id,
        status='confirmed',
    )
    db.add(order)

    await db.commit()
    await db.refresh(order)

    result = await db.execute(
        select(Order)
        .options(selectinload(Order.book))
        .where(Order.id == order.id)
    )
    created_order = result.scalar_one()
    return created_order


async def list_orders(db: AsyncSession) -> list[Order]:
    result = await db.execute(select(Order).options(selectinload(Order.book)))
    return list(result.scalars().all())
