class OracleTool:

    PRODUCTS = {
        "FBR-001": {
            "success": True,
            "product_code": "FBR-001",
            "product_name": "Polyester Staple Fiber",
            "description": "Synthetic fiber used in textile and blended applications.",
            "unit_price": 620,
            "unit_of_measure": "KG",
            "stock_quantity": 18000,
            "status": "ACTIVE"
        },

        "YRN-001": {
            "success": True,
            "product_code": "YRN-001",
            "product_name": "Premium Polyester Yarn",
            "description": "High-quality polyester yarn for textile manufacturing.",
            "unit_price": 850,
            "unit_of_measure": "KG",
            "stock_quantity": 12500,
            "status": "ACTIVE"
        },

        "YRN-002": {
            "success": True,
            "product_code": "YRN-002",
            "product_name": "Industrial Polyester Yarn",
            "description": "High-strength yarn designed for industrial textile applications.",
            "unit_price": 920,
            "unit_of_measure": "KG",
            "stock_quantity": 8500,
            "status": "ACTIVE"
        }
    }

    def get_product(self, product_code: str):

        product_code = product_code.strip().upper()

        return self.PRODUCTS.get(
            product_code,
            {
                "success": False,
                "error": "Product not found"
            }
        )