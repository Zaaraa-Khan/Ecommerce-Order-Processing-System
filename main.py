import csv
from datetime import datetime
import os

# ==========================================
# STEP 2: PRODUCT CATALOGUE
# ==========================================

def load_products():

    products = []

    with open("products.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            row["unit_price"] = float(row["unit_price"])
            row["stock_quantity"] = int(row["stock_quantity"])

            products.append(row)

    return products


def display_products(products):

    print("\n========== PRODUCT CATALOGUE ==========")

    print(f"{'ID':<10} {'PRODUCT':<22} {'PRICE':<12} {'STOCK':<10}")

    print("-" * 55)

    for product in products:

        print(
            f"{product['product_id']:<10} "
            f"{product['product_name']:<22} "
            f"Rs. {product['unit_price']:<8.2f} "
            f"{product['stock_quantity']:<10}"
        )


def find_product(products, product_id):

    for product in products:

        if product["product_id"] == product_id:

            return product

    return None


# ==========================================
# STEP 3: CUSTOMER DETAILS
# ==========================================

def get_customer_details():

    print("\n========== CUSTOMER DETAILS ==========")

    while True:

        customer_name = input("Enter your name: ").strip()

        if customer_name != "":
            break

        print("Name cannot be empty. Try again.")

    while True:

        customer_email = input("Enter your email: ").strip()

        if "@" in customer_email and "." in customer_email:
            break

        print("Please enter a valid email address.")

    return customer_name, customer_email


# ==========================================
# STEP 3: ADD PRODUCTS TO CART
# ==========================================

def add_to_cart(products, cart):

    while True:

        product_id = input("\nEnter Product ID (or type 'done' to finish): ").strip().upper()

        if product_id == "DONE":
            break

        product = find_product(products, product_id)

        if product is None:

            print("Product not found!")
            continue

        # Calculate quantity already added to cart
        existing_quantity = 0

        for item in cart:

            if item["product_id"] == product_id:

                existing_quantity += item["quantity"]

        available_stock = product["stock_quantity"] - existing_quantity

        print("Product:", product["product_name"])
        print("Price: Rs.", product["unit_price"])
        print("Available stock:", available_stock)

        if available_stock <= 0:

            print("Sorry! No more stock available.")
            continue

        try:

            quantity = int(input("Enter quantity: "))

        except ValueError:

            print("Please enter a valid whole number.")
            continue

        if quantity <= 0:

            print("Quantity must be greater than zero.")
            continue

        if quantity > available_stock:

            print("Sorry! Requested quantity exceeds available stock.")
            continue

        # Check whether product is already in cart
        existing_item = None

        for item in cart:

            if item["product_id"] == product_id:

                existing_item = item
                break

        if existing_item is not None:

            existing_item["quantity"] += quantity

        else:

            cart_item = {
                "product_id": product["product_id"],
                "product_name": product["product_name"],
                "price": product["unit_price"],
                "quantity": quantity
            }

            cart.append(cart_item)

        print("Product successfully added to cart!")


# ==========================================
# STEP 3: DISPLAY SHOPPING CART
# ==========================================

def display_cart(cart):

    print("\n========== YOUR SHOPPING CART ==========")

    if len(cart) == 0:

        print("Your cart is empty.")
        return

    subtotal = 0

    print(f"{'PRODUCT':<22} {'PRICE':<12} {'QTY':<8} {'TOTAL':<12}")

    print("-" * 60)

    for item in cart:

        line_total = item["price"] * item["quantity"]

        subtotal += line_total

        print(
            f"{item['product_name']:<22} "
            f"Rs. {item['price']:<8.2f} "
            f"{item['quantity']:<8} "
            f"Rs. {line_total:.2f}"
        )

    print("-" * 60)

    print(f"Cart Subtotal: Rs. {subtotal:.2f}")


# ==========================================
# STEP 4: COUPON MANAGEMENT
# ==========================================

def load_coupons():

    coupons = []

    with open("coupons.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            row["discount_value"] = float(row["discount_value"])
            row["minimum_order"] = float(row["minimum_order"])

            row["active"] = row["active"].strip().lower() == "true"

            coupons.append(row)

    return coupons


# ==========================================
# STEP 4: APPLY COUPON
# ==========================================

def apply_coupon(coupons, coupon_code, subtotal):

    for coupon in coupons:

        if coupon["coupon_code"] == coupon_code:

            if not coupon["active"]:
                print("This coupon is inactive.")
                return 0

            expiry_date = (coupon.get("expiry_date") or "").strip()
            if expiry_date:
                try:
                    expiry = datetime.strptime(expiry_date, "%Y-%m-%d").date()
                except ValueError:
                    print("Invalid expiry date in coupon configuration.")
                    return 0

                if datetime.now().date() > expiry:
                    print("This coupon has expired.")
                    return 0

            if subtotal < coupon["minimum_order"]:

                print("Minimum order amount not reached.")
                return 0

            if coupon["discount_type"] == "percentage":

                discount = subtotal * coupon["discount_value"] / 100

            elif coupon["discount_type"] == "fixed":

                discount = coupon["discount_value"]

            else:

                print("Invalid coupon configuration.")
                return 0

            discount = min(discount, subtotal)

            print("Coupon applied successfully!")

            return round(discount, 2)

    print("Invalid coupon code.")
    return 0


# ==========================================
# STEP 4: BILL CALCULATION
# ==========================================

def calculate_bill(cart, coupons):

    subtotal = 0

    for item in cart:

        subtotal += item["price"] * item["quantity"]

    subtotal = round(subtotal, 2)

    coupon_code = input(
        "\nEnter coupon code (or press Enter to skip): "
    ).strip().upper()

    discount = 0

    if coupon_code != "":

        discount = apply_coupon(coupons, coupon_code, subtotal)

    discounted_subtotal = round(subtotal - discount, 2)

    # Shipping calculation
    if subtotal >= 2000:

        shipping = 0

    else:

        shipping = 100

    # Tax calculation
    tax = round(discounted_subtotal * 0.18, 2)

    # Final amount
    total = round(
        discounted_subtotal + shipping + tax, 2
    )

    # Display final bill
    print("\n====================================")
    print("             FINAL BILL")
    print("====================================")

    print(f"Subtotal:             Rs. {subtotal:.2f}")
    print(f"Discount:            -Rs. {discount:.2f}")
    print(f"Discounted Subtotal:  Rs. {discounted_subtotal:.2f}")
    print(f"Shipping:             Rs. {shipping:.2f}")
    print(f"Tax (18%):            Rs. {tax:.2f}")

    print("------------------------------------")

    print(f"FINAL AMOUNT:         Rs. {total:.2f}")

    print("====================================")

    return {
        "subtotal": subtotal,
        "discount": discount,
        "shipping": shipping,
        "tax": tax,
        "total": total
    }


def generate_order_id():
    highest_number = 0

    for filename in ["orders.csv", "rejected_orders.csv"]:
        try:
            with open(filename, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    order_id = row.get("order_id", "")
                    if order_id.startswith("ORD"):
                        try:
                            number = int(order_id[3:])
                            highest_number = max(highest_number, number)
                        except ValueError:
                            pass
        except FileNotFoundError:
            pass

    return f"ORD{highest_number + 1:03d}"


def save_products(products):
    with open("products.csv", "w", newline="") as file:
        fieldnames = [
            "product_id",
            "product_name",
            "unit_price",
            "stock_quantity"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(products)



def ensure_csv_newline(filename):
    if os.path.exists(filename) and os.path.getsize(filename) > 0:
        with open(filename, "rb+") as file:
            file.seek(-1, 2)
            last_character = file.read(1)

            if last_character not in (b"\n", b"\r"):
                file.write(b"\n")

def save_order(order_id, customer_name, customer_email, bill):
    fieldnames = [
        "order_id", "customer_name", "customer_email", "order_date",
        "subtotal", "discount", "shipping", "tax", "total", "status"
    ]
    ensure_csv_newline("orders.csv")
    with open("orders.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow({
            "order_id": order_id,
            "customer_name": customer_name,
            "customer_email": customer_email,
            "order_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "subtotal": bill["subtotal"],
            "discount": bill["discount"],
            "shipping": bill["shipping"],
            "tax": bill["tax"],
            "total": bill["total"],
            "status": "Confirmed"
        })
        


def save_rejected_order(order_id, customer_name, reason):
    filename = "rejected_orders.csv"
    fieldnames = ["order_id", "customer_name", "reason", "order_date"]

    ensure_csv_newline(filename)

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow({
            "order_id": order_id,
            "customer_name": customer_name,
            "reason": reason,
            "order_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })


def process_order(products, cart, customer_name, customer_email, bill):
    print("\n========== ORDER CONFIRMATION ==========")

    order_id = generate_order_id()

    print("Order ID:", order_id)
    print("Customer:", customer_name)
    print(f"Final Amount: Rs. {bill['total']:.2f}")

    choice = input(
        "\nDo you want to confirm this order? (yes/no): "
    ).strip().lower()

    if choice not in ["yes", "y"]:
        print("\nOrder cancelled. Your stock has not been changed.")

        save_rejected_order(
            order_id,
            customer_name,
            "Customer cancelled the order"
        )
        return

    # Check stock again before confirming the order.
    for item in cart:
        product = find_product(products, item["product_id"])

        if product is None or product["stock_quantity"] < item["quantity"]:
            print("\nOrder rejected! Insufficient stock.")
            print("Your stock has not been changed.")

            save_rejected_order(
                order_id,
                customer_name,
                "Insufficient stock for " + item["product_name"]
            )
            return

    # Reduce stock only after successful confirmation.
    for item in cart:
        product = find_product(products, item["product_id"])
        product["stock_quantity"] -= item["quantity"]

    save_products(products)

    save_order(
        order_id,
        customer_name,
        customer_email,
        bill
    )

    print("\n<========== ORDER SUCCESSFUL ==========>")
    print("Order ID:", order_id)
    print("Order Status: CONFIRMED")
    print(f"Amount Paid: Rs. {bill['total']:.2f}")

    print("\n========== UPDATED STOCK ==========")

    for item in cart:
        product = find_product(products, item["product_id"])
        print(
            product["product_name"],
            "- Remaining Stock:",
            product["stock_quantity"]
        )

    print("\nThank you for shopping with us!")



def rejected_order_report():
    print("\n========== REJECTED ORDER REPORT ==========")

    try:
        with open("rejected_orders.csv", "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            if not reader.fieldnames or "order_id" not in reader.fieldnames:
                print("Invalid rejected orders CSV header.")
                return

            rejected_count = 0

            for row in reader:
                if not row.get("order_id"):
                    continue

                rejected_count += 1

                print("\nOrder ID:", row["order_id"])
                print("Customer:", row.get("customer_name", "Unknown"))
                print("Reason:", row.get("reason", "Not specified"))
                print("Date:", row.get("order_date", "Unknown"))

            print("\nTotal Cancelled/Rejected Orders:", rejected_count)

            if rejected_count == 0:
                print("No cancelled or rejected orders found.")

    except FileNotFoundError:
        print("Rejected orders file not found.")


def main():
    
    
    def daily_order_summary():
        print("\n========== DAILY ORDER SUMMARY ==========")

        selected_date = input(
            "Enter date (YYYY-MM-DD), or press Enter for today: "
        ).strip()

        if selected_date == "":
            selected_date = datetime.now().strftime("%Y-%m-%d")

        try:
            datetime.strptime(selected_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format!")
            return

        total_orders = 0
        total_revenue = 0.0
        total_discount = 0.0

        try:
            with open(
                "orders.csv",
                "r",
                newline="",
                encoding="utf-8-sig"
            ) as file:

                reader = csv.DictReader(file)

                for row in reader:
                    order_date = row.get("order_date", "")
                    status = row.get("status", "").strip().lower()

                    if order_date.startswith(selected_date) and status == "confirmed":
                        total_orders += 1
                        total_revenue += float(row["total"])
                        total_discount += float(row["discount"])

            print("\nDate:", selected_date)
            print("Total Confirmed Orders:", total_orders)
            print(f"Total Revenue: Rs. {total_revenue:.2f}")
            print(f"Total Discounts: Rs. {total_discount:.2f}")

        except FileNotFoundError:
            print("Orders file not found.")
        except (KeyError, ValueError) as error:
            print("Error reading order records:", error)

        products = load_products()
        coupons = load_coupons()

        print("\n====================================")
        print("   E-COMMERCE ORDER PROCESSING SYSTEM")
        print("====================================")

        print("\nWelcome to our Online Store!")

        customer_name, customer_email = get_customer_details()

        cart = []

        display_products(products)
        add_to_cart(products, cart)
        display_cart(cart)

        if len(cart) > 0:
            bill = calculate_bill(cart, coupons)

            process_order(
                products,
                cart,
                customer_name,
                customer_email,
                bill
            )
        else:
            print("\nNo order placed because your cart is empty.")


        print("\n========== REPORTING MENU ==========")
        print("1. Daily Order Summary")
        print("2. Rejected Order Report")
        print("3. Exit")

        
    while True:
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            daily_order_summary()

        elif choice == "2":
            rejected_order_report()

        elif choice == "3":
            print("Exiting the system. Thank you!")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
