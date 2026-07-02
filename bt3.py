from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Dict, Any

app = FastAPI(title="E-Commerce Order API System")


products_db: List[Dict[str, Any]] = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]

orders_db: List[Dict[str, Any]] = []


class OrderCreate(BaseModel):
    product_id: int
    quantity: int


@app.post("/orders", status_code=status.HTTP_201_CREATED)
def create_order(order_data: OrderCreate):
    # Bước 1: Lấy dữ liệu từ request
    p_id = order_data.product_id
    qty = order_data.quantity

  
    if qty <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Số lượng mua phải lớn hơn 0"
        )


    target_product = None
    for product in products_db:
        if product["id"] == p_id:
            target_product = product
            break
            

    if not target_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sản phẩm không tồn tại"
        )

  
    if qty > target_product["stock"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sản phẩm không đủ số lượng trong kho"
        )


    target_product["stock"] -= qty

 
    new_order = {
        "order_id": len(orders_db) + 1,
        "product_id": p_id,
        "product_name": target_product["name"],
        "quantity": qty,
        "total_price": qty * target_product["price"]
    }
    orders_db.append(new_order)


    return {
        "message": "Tạo đơn hàng thành công!",
        "order": new_order
    }


@app.get("/debug-db")
def get_current_db():
    return {
        "products_db": products_db,
        "orders_db": orders_db
    }