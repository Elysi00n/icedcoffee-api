from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Temporary database
orders_db = []
order_counter = 1  # auto-increment for order IDs

# Order model
class Order(BaseModel):
    order_id: int
    customer_name: str
    coffee_type: str
    size: str
    price: float
    status: str

class CreateOrder(BaseModel):
    customer_name: str
    coffee_type: str
    size: str
    price: float
    status: str

@app.get("/")
def home():
    return {"message": "Welcome to Iced Coffee API"}

# Get all orders
@app.get("/orders/", response_model=List[Order])
def get_orders():
    return orders_db

# Create order
@app.post("/orders/", response_model=Order)
def create_order(order: CreateOrder):
    global order_counter
    new_order = Order(
        order_id=order_counter,
        customer_name=order.customer_name,
        coffee_type=order.coffee_type,
        size=order.size,
        price=order.price,
        status=order.status
    )
    orders_db.append(new_order)
    order_counter += 1
    return new_order

# Update order
@app.put("/orders/{order_id}", response_model=Order)
def update_order(order_id: int, updated_order: CreateOrder):
    for order in orders_db:
        if order.order_id == order_id:
            order.customer_name = updated_order.customer_name
            order.coffee_type = updated_order.coffee_type
            order.size = updated_order.size
            order.price = updated_order.price
            order.status = updated_order.status
            return order
    raise HTTPException(status_code=404, detail="Order not found")

# Delete order
@app.delete("/orders/{order_id}")
def delete_order(order_id: int):
    for index, order in enumerate(orders_db):
        if order.order_id == order_id:
            del orders_db[index]
            return {"message": f"Order {order_id} deleted successfully"}
    raise HTTPException(status_code=404, detail="Order not found")
