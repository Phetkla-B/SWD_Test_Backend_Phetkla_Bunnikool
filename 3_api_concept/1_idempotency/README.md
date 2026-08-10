## Question
![](/assets/q_idempotency.png)
## Response Section

Idenpotency คือ คุณสมบัติที่ทำให้การส่ง Request เติมซ้ำหลายครั้งได้ผลลัพธ์สุดท้ายเหมือนกับการส่งเพียงครั้งเดียว
ตัวอย่างเช่น ระบบสั่งซื้อสินค้า หากผู้ใช้กดปุ่มสั่งซื้อแล้วเกิดปัญหา ทำให้ไม่แน่ใจว่า Request สำเร็จหรือไม่ ผู้ใช้อาจกดซ้ำหลายครั้ง ถ้า API รองรับ Idenpotency ระบบควรสร้าง Order เพียงครั้งเดียว ไม่ควรสร้าง Order ซ้ำ


from fastapi import FastAPI, Header, HTTPException

app = FastAPI()

idempotency_store = {}

@app.post("/orders")
def create_order(
    product_id: int,
    idempotency_key: str = Header(...)
):
    if idempotency_key in idempotency_store:
        return idempotency_store[idempotency_key]

    order = {
        "order_id": 1001,
        "product_id": product_id,
        "status": "create"
    }

    idempotency_store[idempotency_key] = order

    return order