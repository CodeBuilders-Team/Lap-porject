import os

medicines = [
    {"name": "Panadol", "price": 15.0, "stock": 50},
    {"name": "Amoxicillin", "price": 30.0, "stock": 20},
    {"name": "Vitamin C", "price": 10.0, "stock": 0}
]

def login(username: str, password: str) -> bool:
    """التحقق من بيانات الدخول باستخدام متغيرات البيئة."""
    expected_user = os.getenv("ADMIN_USER", "admin")
    expected_pass = os.getenv("ADMIN_PASS", "12345")
    return username == expected_user and password == expected_pass

def calculate_total(price: float, quantity: int, discount: float) -> float:
    """حساب التكلفة الإجمالية بعد الخصم مع التحقق من القيم."""
    if price < 0 or quantity < 0:
        return 0.0
    total = price * quantity
    if 0 < discount <= 100:
        total -= total * (discount / 100)
    return round(total, 2)

def check_stock(med_name: str) -> str:
    """التحقق من توفر الدواء في المخزون."""
    for med in medicines:
        if med["name"].lower() == med_name.lower():
            return "Available" if med["stock"] > 0 else "Out of stock"
    return "Not found"

def calculate_average_price(total_sum: float, count: int) -> float:
    """حساب متوسط السعر مع الحماية من القسمة على صفر."""
    if count <= 0:
        return 0.0
    return round(total_sum / count, 2)

if __name__ == "__main__":
    print("Welcome to Pharmacy System")
    if login("admin", "12345"):
        print("Login Successful!")
        print("Panadol status:", check_stock("Panadol"))
        print("Total bill:", calculate_total(15.0, 2, 10))
