
# Salon Inventory Management System

## 1. Project Description

The Salon Inventory Management System is a full-stack application designed to help hair salons manage products and supplies used in daily operations.

The application allows employees to monitor inventory quantities, record stock transactions, review inventory summaries, document product inspections, and monitor warehouse storage conditions.

The system uses MySQL for relational inventory data and MongoDB for product inspections and warehouse observations.

## 2. Technologies Used

- Python
- FastAPI
- HTML, CSS, JavaScript
- MySQL
- MongoDB Atlas
- PyMongo
- mysql-connector-python
- python-dotenv
- Uvicorn

## 3. Project Structure

- `main.py` - FastAPI backend and application endpoints.
- `database.py` - MySQL database connection.
- `mongo_database.py` - MongoDB connection and index creation.
- `seed_mongo.py` - MongoDB sample data.
- `templates/index.html` - Frontend application.
- `.env.example` - Example environment configuration.
- SQL script - MySQL database schema and sample data.

## 4. Requirements

Install Python 3.11 or later, MySQL Server, and access to a MongoDB Atlas cluster.

Install the Python dependencies:

```bash
pip install fastapi uvicorn mysql-connector-python pymongo certifi dnspython python-dotenv
```

## 5. Environment Configuration

Create a `.env` file in the project root using `.env.example` as a template.

Enter your own MySQL and MongoDB connection information.

Do not upload the `.env` file or database credentials to GitHub.

## 6. MySQL Setup

1. Open MySQL Workbench.
2. Open the provided SQL setup script.
3. Execute the script to create the database tables and insert sample data.
4. Confirm that the `storageroom` database and its tables were created.

## 7. MongoDB Setup

1. Create or access a MongoDB Atlas cluster.
2. Configure your MongoDB connection string in `.env`.
3. Run the MongoDB seed script:

```bash
python seed_mongo.py
```

The application creates the following indexes through `mongo_database.py`:

- `product_inspections`: `product_id` ascending, `inspection_date` descending.
- `warehouse_observations`: `warehouse_id` ascending, `recorded_at` descending.

## 8. Running the Application

From the project directory, run:

```bash
python -m uvicorn main:app --reload
```

Open the application in your browser:

http://127.0.0.1:8000

FastAPI documentation is available at:

http://127.0.0.1:8000/docs

## 9. Application Features

- View and search product inventory.
- Filter products by category.
- View transaction history.
- Review inventory summaries by category and warehouse.
- Add new products.
- Update existing stock quantities.
- Record and review product inspections.
- View warehouse temperature, humidity, and storage observations.

## 10. Database Design

### MySQL

The relational database contains five main tables:

- Categories
- Shops
- Warehouses
- Products
- Stock_Transactions

### MongoDB

The NoSQL database contains two collections:

- `product_inspections`
- `warehouse_observations`

These collections store inspection details and warehouse environmental observations.
