from database import get_connection

try:
    connection = get_connection()
    print("SUCCESS!!")
    cursor= connection.cursor()
    cursor.execute("SELECT*from Products")
    products = cursor.fetchall()
    print("Products found:", len(products))
    for product in products:
        print(product)
    cursor.close()
    connection.close()
except Exception as error:
    print("Connection failed:", error)
