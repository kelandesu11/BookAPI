from pydantic import BaseModel, Field, ConfigDict

from .book import BookResponse

class OrderCreate(BaseModel):
    """OrderCreate is the model used to create a new order.
    Any POST request body sent to the create-order endpoint must match this model."""

    customer_name: str = Field(..., min_length=1, max_length=255)
    quantity: int = Field(..., gt=0)
    book_id: int = Field(..., gt=0)

class OrderResponse(BaseModel):
    """OrderResponse is the model used to return order data in API responses."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_name: str
    quantity: int
    status: str
    book_id: int # Foreign key to the related book

class OrderWithBookResponse(BaseModel):
    """OrderWithBookResponse is the model used to return order data along with book details in API responses."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_name: str
    quantity: int
    status: str
    book: BookResponse 