from app.tools.oracle_tool import OracleTool


oracle = OracleTool()


test_products = [
    "FBR-001",
    "YRN-001",
    "YRN-002",
    "ABC-999"
]


for product_code in test_products:

    print("=" * 60)
    print(f"Testing: {product_code}")

    try:

        result = oracle.get_product(product_code)

        print(result)

    except Exception as e:

        print(f"ERROR: {e}")