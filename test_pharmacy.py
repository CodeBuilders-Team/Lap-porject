import unittest
from pharmacy import login, calculate_total, check_stock, calculate_average_price

class TestPharmacySystem(unittest.TestCase):

    # اختبار 1: نجاح تسجيل الدخول ببيانات صحيحة
    def test_login_success(self):
        self.assertTrue(login("admin", "12345"))

    # اختبار 2: فشل تسجيل الدخول ببيانات خاطئة
    def test_login_failure(self):
        self.assertFalse(login("admin", "wrong_pass"))

    # اختبار 3: حساب الفاتورة الإجمالية مع الخصم
    def test_calculate_total_with_discount(self):
        self.assertEqual(calculate_total(100.0, 2, 10), 180.0)

    # اختبار 4: التحقق من توفر دواء في المخزون
    def test_check_stock_available(self):
        self.assertEqual(check_stock("Panadol"), "Available")

    # اختبار 5: الحماية من القسمة على صفر عند حساب المتوسط
    def test_average_price_zero_count(self):
        self.assertEqual(calculate_average_price(500.0, 0), 0.0)

if __name__ == "__main__":
    unittest.main()
