import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from db import init_db
from middleware import logging_middleware
from routers import books, orders

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s',
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(
    title='Book Orders API',
    description='An API for managing books and orders',
    version='1.0.0',
    lifespan=lifespan,
)

app.middleware('http')(logging_middleware)
app.include_router(books.router)
app.include_router(orders.router)


@app.get('/')
async def root():
    return {'message': 'Book Orders API is running'}
