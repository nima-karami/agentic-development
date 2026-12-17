from fastapi import FastAPI

app = FastAPI()


@app.get("/invoices/{invoice_id}")
def get_invoice(invoice_id: int):
    return {"id": invoice_id, "status": "draft"}
