from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    target_order = None
    for order in orders_db:
        if order["id"] == order_id:
            target_order = order
            break
            
    if not target_order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Đơn hàng không tồn tại!"
        )
        
    return target_order

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    target_order = None
    for order in orders_db:
        if order["id"] == order_id:
            target_order = order
            break
    
    if not target_order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Đơn hàng không tồn tại!"
        )
        
    if data.status not in ["PENDING", "SHIPPING", "DELIVERED"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Trạng thái không hợp lệ! Chỉ chấp nhận PENDING, SHIPPING hoặc DELIVERED."
        )
        
    target_order["status"] = data.status
    return {"statusCode": 200, "message": "Cập nhật thành công", "data": target_order}