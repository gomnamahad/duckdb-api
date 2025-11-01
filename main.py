from fastapi import FastAPI
import duckdb
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# اجازه دسترسی از هر منبع (برای وب)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# اتصال به دیتابیس
con = duckdb.connect('customers.duckdb')

@app.get("/search")
def search(q: str):
    query = f"""
    SELECT * FROM customers
    WHERE first_name LIKE '%{q}%'
       OR last_name LIKE '%{q}%'
       OR national_code LIKE '%{q}%'
    LIMIT 50
    """
    results = con.execute(query).fetchall()
    return {"results": results}
