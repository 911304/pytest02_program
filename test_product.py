# test_product.py
from product import product_details

def test_product_details():
    details = product_details("item", "1001", 5, 1500)
    assert details == {
        "Product Name": "item",
        "Product ID": "1001",
        "Product Quantity": 5,
        "Product Price": 1500
    }