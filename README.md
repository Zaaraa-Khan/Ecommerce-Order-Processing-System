# E-Commerce Order Processing System

A Python-based console application developed as part of the **LEARNDEPTH Academy Python Internship – Project 03**.

The system manages an online store's product catalogue, shopping cart, customer orders, coupon discounts, billing, inventory updates, and order reports.

## Features

- **Product Catalogue:** Displays product IDs, names, prices, and available stock.
- **Customer Details:** Collects customer name and email.
- **Shopping Cart:** Allows customers to add multiple products and quantities.
- **Stock Validation:** Prevents customers from ordering more items than are available.
- **Coupon System:** Supports percentage-based and fixed-amount discounts.
- **Billing:** Calculates subtotal, discounts, shipping charges, tax, and final payable amount.
- **Order Processing:** Confirms or cancels orders based on customer confirmation.
- **Inventory Management:** Updates product stock only after successful order confirmation.
- **Order Reports:** Generates daily order summaries and rejected/cancelled order reports.
- **CSV File Handling:** Stores products, coupons, confirmed orders, and rejected orders in CSV files.

## Technologies Used

- Python
- CSV File Handling
- Dictionaries and Lists
- Functions and Conditional Statements
- Loops and Input Validation

## Project Structure

```text
Ecommerce_Order_Processing_System/
│
├── main.py
├── products.csv
├── coupons.csv
├── orders.csv
├── rejected_orders.csv
└── README.md
```

## How to Run the Project

### 1. Install Python

Make sure Python 3 is installed on your computer.

### 2. Download or Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

Alternatively, download the project ZIP file and extract it.

### 3. Open the Project Folder

Open the project folder in VS Code or a terminal.

### 4. Run the Application

```bash
python main.py
```

## Available Coupon Codes

| Coupon Code | Discount | Minimum Order |
|---|---:|---:|
| SAVE10 | 10% | ₹1,000 |
| FLAT200 | ₹200 | ₹3,000 |
| WELCOME5 | 5% | ₹500 |

Coupons are subject to their active status and eligibility conditions.

## Billing Rules

- Shipping charge: ₹100 for orders below ₹2,000.
- Free shipping: Orders of ₹2,000 or above.
- Tax: 18% on the discounted subtotal.
- Invalid or ineligible coupons are not applied.

## Data Storage

The application uses CSV files to store and manage information:

- `products.csv` – Product details and stock quantities.
- `coupons.csv` – Coupon codes and discount information.
- `orders.csv` – Confirmed order records.
- `rejected_orders.csv` – Cancelled or rejected order records.

## Project Objective

The objective of this project is to demonstrate practical Python programming concepts by developing an order processing system that handles customer purchases, validates inventory, calculates bills, manages coupons, and generates reports.

**Developed as part of the LEARNDEPTH Academy Python Internship.**