# Inventory & Order Management System

A backend application built using Python, FastAPI and PostgreSQL to manage product inventory and customer orders through RESTful APIs.

## Features

- Create, retrieve, update and delete products.
- Create and retrieve customer orders.
- Cancel orders and restore product stock.
- Automatically calculate order totals based on product price and quantity.
- Validate product availability before placing orders.
- Prevent orders with invalid quantities or insufficient stock.
- Store application data in PostgreSQL.

## Tech Stack

- **Language:** Python
- **Backend Framework:** FastAPI
- **Database:** PostgreSQL (Neon)
- **ORM:** SQLAlchemy
- **Data Validation:** Pydantic
- **Server:** Uvicorn
- **Version Control:** Git and GitHub

## API Endpoints

### Products

| Method | Endpoint | Description |
|---|---|---|
| POST | `/products/` | Create a product |
| GET | `/products/` | Retrieve all products |
| GET | `/products/{product_id}` | Retrieve a product |
| PUT | `/products/{product_id}` | Update a product |
| DELETE | `/products/{product_id}` | Delete a product |

### Orders

| Method | Endpoint | Description |
|---|---|---|
| POST | `/orders/` | Create an order |
| GET | `/orders/` | Retrieve all orders |
| GET | `/orders/{order_id}` | Retrieve an order |
| DELETE | `/orders/{order_id}` | Cancel an order and restore stock |

## Installation and Setup

1. Clone the repository:

   `git clone YOUR_GITHUB_REPOSITORY_URL`

2. Navigate to the project directory:

   `cd inventory-management`

3. Create a virtual environment:

   `python -m venv venv`

4. Activate the environment:

   `venv\Scripts\activate`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Create a `.env` file in the project root and configure your database:

   `DATABASE_URL=your_postgresql_connection_string`

7. Start the server:

   `uvicorn app.main:app --reload`

8. Open the API documentation:

   `http://127.0.0.1:8000/docs`

## Database

The application uses PostgreSQL to persist product and order information. SQLAlchemy handles database operations and relationships between products and orders.

## Future Improvements

- User authentication and authorization.
- Order status management.
- Pagination and search functionality.
- Automated testing.
- Deployment to a cloud platform.