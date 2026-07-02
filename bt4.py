from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="Secure Payment Lookup API System")


orders_list = [
    {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
]


orders_dict = {
    order["id"]: {
        "payment_status": order["payment_status"],
        "method": order["method"]
    } 
    for order in orders_list
}


@app.get("/orders/{order_id}/payment", status_code=status.HTTP_200_OK)
def get_payment_history(order_id: int):
    try:

        payment_info = orders_dict.get(order_id)

        
        if payment_info is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Đơn hàng không tồn tại trên hệ thống"
            )

      
        return {
            "order_id": order_id,
            "payment_status": payment_info["payment_status"],
            "method": payment_info["method"]
        }

    except HTTPException as http_exc:
       
        raise http_exc

    except Exception as raw_error:
       
        print(f"[CRITICAL ERROR LOG]: Thao tác thất bại. Chi tiết lỗi: {str(raw_error)}")
        
      
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Đã xảy ra sự cố hệ thống. Vui lòng thử lại sau!"
        )