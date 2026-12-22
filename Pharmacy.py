import os
import sys

# قاعدة بيانات بسيطة للصيدلية
medicines = [
    {"name": "Panadol", "price": 15.0, "stock": 50},
    {"name": "Amoxicillin", "price": 30.0, "stock": 20},
    {"name": "Vitamin C", "price": 10.0, "stock": 0}
]

def login(username, password):
    # مشكلة أمنية: كلمة مرور مكتوبة داخل الكود (Hardcoded Password)
    if username == "admin" and password == "12345":
        return True
    else:
        return False

def calculate_total(price, quantity, discount):
    # متغير غير مستخدم (Unused variable)
    tax = 0.15
    if price < 0 or quantity < 0:
        return 0
    total = price * quantity
    if discount > 0:
        total = total - (total * discount / 100)
    return total

def check_stock(med_name):
    # كود مكرر وغير منظم
    for m in medicines:
        if m["name"] == med_name:
            if m["stock"] > 0:
                return "Available"
            else:
                return "Out of stock"
    return "Not found"

def calculate_average_price(total_sum, count):
    # خطأ برمجي محتمل: القسمة على صفر (Division by zero risk)
    return total_sum / count

def empty_function():
    # دالة فارغة (Code Smell)
    pass

if __name__ == "__main__":
    print("Welcome to Pharmacy System")
    if login("admin", "12345"):
        print("Login Successful!")
        print("Panadol status:", check_stock("Panadol"))
        print("Total bill:", calculate_total(15.0, 2, 10))
