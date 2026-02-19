class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show_info(self):
        return f"{self.name} ราคา {self.price} บาท"
class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        self.items.append(product)
        print(f"เพิ่ม {product.name} ลงตะกร้าแล้ว")

    def get_total_price(self):
        total = 0
        for item in self.items:
            total += item.price
        return total
class Customer:
    def __init__(self, name):
        self.name = name
        self.cart = Cart()

    def add_to_cart(self, product):
        self.cart.add_product(product)

    def checkout(self):
        total = self.cart.get_total_price()
        print(f"{self.name} ต้องจ่ายทั้งหมด {total} บาท")
# สร้างสินค้า
p1 = Product("กันแดดNIVEA", 89)
p2 = Product("เจลว่านห่างจระเข้", 49)

# สร้างลูกค้า
customer = Customer("อิเรืองเเสง")

# ลูกค้าเลือกสินค้า
customer.add_to_cart(p1)
customer.add_to_cart(p2)

# ชำระเงิน
customer.checkout()