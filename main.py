from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
from database import get_connection
from pydantic import BaseModel
from fastapi import HTTPException
from mongo_database import get_mongo_db
from datetime import datetime, timezone
app = FastAPI()
class ProductCreate(BaseModel):
    sku: str
    product_label: str
    category_id: int
    shop_id: int
    warehouse_id: int
    unit_price: float
    quantity_stock: int
    reorder_level: int
class InspectionCreate(BaseModel):
    product_id: int
    condition: str
    inspector: str
    findings: list[str]
    additional_notes: str = ""

class StockUpdate(BaseModel):
    quantity_stock: int
@app.get("/")
def home():
    return FileResponse(
        Path(__file__).parent / "templates" / "index.html"
    )

@app.get("/products")
def get_products():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            p.product_id,
            p.sku,
            p.product_label,
            c.category_label,
            s.shop_label,
            w.warehouse_label,
            p.unit_price,
            p.quantity_stock,
            p.reorder_level
        FROM Products p
        JOIN Categories c
            ON p.category_id = c.category_id
        JOIN Shops s
            ON p.shop_id = s.shop_id
        JOIN Warehouses w
            ON p.warehouse_id = w.warehouse_id
        ORDER BY p.product_label
    """)

    products = cursor.fetchall()
    cursor.close()
    connection.close()

    return products


@app.get("/transactions")
def get_transactions(search: str = ""):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            st.transaction_id,
            st.transaction_type,
            st.quantity_change,
            st.tdate,
            st.reason,
            p.sku,
            p.product_label,
            c.category_label,
            s.shop_label
        FROM Stock_Transactions st
        JOIN Products p
            ON st.product_id = p.product_id
        JOIN Categories c
            ON p.category_id = c.category_id
        JOIN Shops s
            ON p.shop_id = s.shop_id
        WHERE p.product_label LIKE %s
           OR p.sku LIKE %s
        ORDER BY st.tdate DESC
    """, (f"%{search}%", f"%{search}%"))

    transactions = cursor.fetchall()
    cursor.close()
    connection.close()

    return transactions
@app.get("/summary/category")
def category_summary():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            c.category_label,
            COUNT(p.product_id) AS total_products,
            SUM(p.quantity_stock) AS total_units
        FROM Categories c
        LEFT JOIN Products p
            ON c.category_id = p.category_id
        GROUP BY c.category_id, c.category_label
        ORDER BY total_units DESC
    """)

    results = cursor.fetchall()
    cursor.close()
    connection.close()

    return results
@app.get("/summary/warehouse")
def warehouse_summary():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            w.warehouse_label,
            COUNT(p.product_id) AS total_products,
            SUM(p.quantity_stock) AS total_units
        FROM Warehouses w
        LEFT JOIN Products p
            ON w.warehouse_id = p.warehouse_id
        GROUP BY w.warehouse_id, w.warehouse_label
        ORDER BY total_units DESC
    """)

    results = cursor.fetchall()
    cursor.close()
    connection.close()

    return results

@app.post("/products")
def add_product(product: ProductCreate):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO Products (
            sku,
            product_label,
            category_id,
            shop_id,
            warehouse_id,
            unit_price,
            quantity_stock,
            reorder_level
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        product.sku,
        product.product_label,
        product.category_id,
        product.shop_id,
        product.warehouse_id,
        product.unit_price,
        product.quantity_stock,
        product.reorder_level
    ))

    connection.commit()
    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return {"message": "Product added successfully", "product_id": new_id}

@app.put("/products/{product_id}/stock")
def update_stock(product_id: int, stock: StockUpdate):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE Products
        SET quantity_stock = %s
        WHERE product_id = %s
    """, (stock.quantity_stock, product_id))

    connection.commit()

    if cursor.rowcount == 0:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail="Product not found")

    cursor.close()
    connection.close()

    return {"message": "Stock updated successfully"}
@app.get("/form-options")
def get_form_options():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT category_id, category_label
        FROM Categories
        ORDER BY category_label
    """)
    categories = cursor.fetchall()

    cursor.execute("""
        SELECT shop_id, shop_label
        FROM Shops
        ORDER BY shop_label
    """)
    shops = cursor.fetchall()

    cursor.execute("""
        SELECT warehouse_id, warehouse_label
        FROM Warehouses
        ORDER BY warehouse_label
    """)
    warehouses = cursor.fetchall()

    cursor.close()
    connection.close()

    return {
        "categories": categories,
        "shops": shops,
        "warehouses": warehouses
    }
@app.get("/inspections/{product_id}")
def get_inspections(product_id: int):
    db = get_mongo_db()

    inspections = list(
        db.product_inspections.find(
            {"product_id": product_id}
        ).sort("inspection_date", -1)
    )

    for inspection in inspections:
        inspection["_id"] = str(inspection["_id"])
        inspection["inspection_date"] = inspection["inspection_date"].isoformat()

    return inspections
@app.get("/warehouse-observations/{warehouse_id}")
def get_warehouse_observations(warehouse_id: int):
    db = get_mongo_db()

    observations = list(
        db.warehouse_observations.find(
            {"warehouse_id": warehouse_id}
        ).sort("recorded_at", -1)
    )

    for observation in observations:
        observation["_id"] = str(observation["_id"])
        observation["recorded_at"] = observation["recorded_at"].isoformat()

    return observations
@app.post("/inspections")
def add_inspection(inspection: InspectionCreate):
    db = get_mongo_db()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT product_id FROM Products WHERE product_id = %s",
        (inspection.product_id,)
    )

    product = cursor.fetchone()

    cursor.close()
    connection.close()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    new_inspection = {
        "product_id": inspection.product_id,
        "inspection_date": datetime.now(timezone.utc),
        "condition": inspection.condition,
        "inspector": inspection.inspector,
        "findings": inspection.findings,
        "additional_notes": inspection.additional_notes
    }

    result = db.product_inspections.insert_one(new_inspection)

    return {
        "message": "Inspection added successfully!",
        "inspection_id": str(result.inserted_id)
    }
