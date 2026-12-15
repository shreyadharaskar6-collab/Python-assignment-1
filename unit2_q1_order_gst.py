# Function Calling Flow: Order Total & GST Calculation
def calculate_sales_tax(price, product_type):
    gst_rates = {
        "essential": 5,
        "electronics": 18,
        "luxury": 28
    }
    rate = gst_rates.get(product_type.lower(), 12)  # Default 12% GST for standard items
    tax_amount = (price * rate) / 100
    return rate, tax_amount

def order_total(products):
    processed_items = []
    grand_total = 0

    for name, p_type, price in products:
        gst_rate, gst_amount = calculate_sales_tax(price, p_type)
        final_price = price + gst_amount
        grand_total += final_price
        processed_items.append({
            "name": name,
            "type": p_type,
            "price": price,
            "gst_rate": gst_rate,
            "gst_amount": gst_amount,
            "total": final_price
        })

    # Sort purchased products by applied GST rate
    processed_items.sort(key=lambda x: x["gst_rate"])

    print("\n--- Order Summary (Sorted by Applied GST) ---")
    for item in processed_items:
        print(f"{item['name']} ({item['type']}) | Base: {item['price']:.2f} | "
              f"GST: {item['gst_rate']}% ({item['gst_amount']:.2f}) | Total: {item['total']:.2f}")

    print(f"\nNumber of Products Purchased: {len(processed_items)}")
    print(f"Total Product Purchase Amount: {grand_total:.2f}")

# Taking user input for products
n = int(input("Enter number of products to purchase: "))
cart = []
for i in range(n):
    print(f"\nProduct {i + 1}:")
    p_name = input("Enter product name: ")
    p_type = input("Enter product type (essential / standard / electronics / luxury): ")
    p_price = float(input("Enter product price: "))
    cart.append((p_name, p_type, p_price))

order_total(cart)
