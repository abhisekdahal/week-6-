from discount import final_price, TAX_RATE


products = [
    ("Laptop", 85000, 10),
    ("Headphones", 4500, 15),
    ("Phone Case", 800, 5),
    ("USB Cable", 600, 0),
]


print("===================================")
print("Shopping Discount Calculator")
print("===================================")

# Confirm that TAX_RATE was imported correctly
print(f"VAT Tax Rate: {TAX_RATE * 100:.0f}%")
print()

print("Product Details:")
print("-----------------------------------")

for product_name, original_price, discount_pct in products:

    price = final_price(original_price, discount_pct)

    print(f"Product: {product_name}")
    print(f"Original Price: NPR {original_price:.2f}")
    print(f"Discount: {discount_pct}%")
    print(f"Final Price: NPR {price:.2f}")
    print("-----------------------------------")