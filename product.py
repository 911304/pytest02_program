def product_details(name, product_id, quantity, price):
    return {
        "Product Name": name,
        "Product ID": product_id,
        "Product Quantity": quantity,
        "Product Price": price
    }

if __name__ == "__main__":
    details = product_details("item", "1001", 5, 1500)
    for key, value in details.items():
        print(f"{key}: {value}")