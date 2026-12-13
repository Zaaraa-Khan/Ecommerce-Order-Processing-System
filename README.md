# E-Commerce Order Processing System

A Python-based console application developed as part of the **LEARNDEPTH Academy Python Internship – Project 03**.

This project simulates an online store's order processing workflow, including product management, shopping cart operations, coupon validation, billing, inventory management, and order reporting.

## Features

- **Product Catalogue:** Displays product IDs, names, prices, and available stock.
- **Customer Details:** Collects customer name and email.
- **Shopping Cart:** Allows customers to add multiple products and quantities.
- **Stock Validation:** Prevents orders that exceed available inventory.
- **Coupon System:** Supports percentage-based and fixed-amount discounts.
- **Billing:** Calculates subtotal, discounts, shipping charges, tax, and final payable amount.
- **Order Processing:** Supports order confirmation and cancellation.
- **Inventory Management:** Updates stock only after successful order confirmation.
- **Order Reports:** Generates daily order summaries and rejected/cancelled order reports.
- **CSV File Handling:** Stores product, coupon, and order information using CSV files.

## Technologies Used

- Python 3
- CSV File Handling
- Lists and Dictionaries
- Functions
- Loops and Conditional Statements
- Input Validation

## Project Structure

```text
Ecommerce-Order-Processing-System/
│
├── main.py
├── products.csv
├── coupons.csv
├── orders.csv              (local file, excluded from GitHub)
├── rejected_orders.csv     (local file, excluded from GitHub)
├── .gitignore
└── README.md
```

**Note:** `orders.csv` and `rejected_orders.csv` may contain customer information. These files are intentionally excluded from the public GitHub repository to protect privacy. Keep your local copies safe.

## How to Run the Project

### 1. Install Python

Install Python 3 on your computer.

### 2. Clone the Repository

```bash
git clone https://github.com/Zaaraa-Khan/Ecommerce-Order-Processing-System.git
```

### 3. Open the Project Folder

```bash
cd Ecommerce-Order-Processing-System
```

### 4. Run the Application

```bash
python main.py
```

Use your local order-history CSV files when running the application if you already have them. Do not upload real customer records to a public repository.

## Available Coupon Codes

| Coupon Code | Discount | Minimum Order |
|---|---:|---:|
| SAVE10 | 10% | ₹1,000 |
| FLAT200 | ₹200 | ₹3,000 |
| WELCOME5 | 5% | ₹500 |

Coupons are subject to active status and eligibility conditions.

## Billing Rules

- Shipping charge: ₹100 for orders below ₹2,000.
- Free shipping: Orders of ₹2,000 or above.
- Tax: 18% on the discounted subtotal.
- Invalid or ineligible coupons are not applied.

## Data Storage

The application uses CSV files for data storage:

- `products.csv` – Product details and stock quantities.
- `coupons.csv` – Coupon codes and discount information.
- `orders.csv` – Confirmed order records (kept locally).
- `rejected_orders.csv` – Cancelled or rejected order records (kept locally).

## Project Objective

The objective of this project is to demonstrate practical Python programming concepts by developing an order processing system that manages customer purchases, validates inventory, calculates bills, applies discounts, and generates order reports.

---

**Developed as part of the LEARNDEPTH Academy Python Internship – Project 03.**