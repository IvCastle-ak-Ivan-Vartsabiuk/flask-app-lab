import unittest
from app import app


class ProductsBlueprintTestCase(unittest.TestCase):

    def setUp(self):
        """Налаштування клієнта тестування."""
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_products_page(self):
        """Тест сторінки зі списком продуктів."""
        response = self.client.get("/products/", follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Список продуктів".encode('utf-8'), response.data)

    def test_product_detail_page(self):
        """Тест сторінки з деталями про продукт."""
        response = self.client.get("/products/Ноутбук")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Ноутбук".encode('utf-8'), response.data)


if __name__ == "__main__":
    unittest.main()
