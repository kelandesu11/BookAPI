from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from dependencies import get_db
from schemas import OrderCreate, OrderWithBookResponse
from services.orders import create_order, list_orders

router = APIRouter(prefix='/orders', tags=['orders'])

LOG_FILE = Path('order_confirmations.log')


def write_order_confirmation_to_file(order_id: int, customer_name: str, quantity: int, book_title: str) -> None:
    with LOG_FILE.open('a', encoding='utf-8') as file:
        file.write(
            f'order_id={order_id} customer={customer_name} quantity={quantity} book="{book_title}"\n'
        )


@router.post('/', response_model=OrderWithBookResponse)
async def create_order_endpoint(
    payload: OrderCreate,
    background_tasks: BackgroundTasks,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    order = await create_order(db=db, payload=payload)
    background_tasks.add_task(
        write_order_confirmation_to_file,
        order.id,
        order.customer_name,
        order.quantity,
        order.book.title,
    )
    return order


@router.get('/', response_model=list[OrderWithBookResponse])
async def list_orders_endpoint(db: Annotated[AsyncSession, Depends(get_db)]):
    return await list_orders(db=db)
