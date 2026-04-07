# class Product:
#     def __init__(self, name, price, quantity):
#         self.__name = name
#         self.__price = price
#         self.__quantity = quantity
#
#     def get_info(self):
#         return f'Имя: {self.__name}, Цена: {self.__price}, Количество: {self.__quantity}'
#
#     def buy(self, amount):
#         if amount <= 0:
#             return "Введите корректное количество"
#
#         if amount > self.__quantity:
#             return "Недостаточно товара"
#
#         self.__quantity -= amount
#         return f"Вы купили {amount} единиц товара"
#
#     def __str__(self):
#         return self.get_info()
#
#
# class Electronic(Product):
#     def __init__(self, name, price, quantity, warranty_period):
#         super().__init__(name, price, quantity)
#         self.warranty_period = warranty_period
#
#     def get_info(self):
#         base_info = super().get_info()
#         return f"{base_info}, Гарантия: {self.warranty_period} месяцев"
#
#
# class Clothing(Product):
#     def __init__(self, name, price, quantity, size, material):
#         super().__init__(name, price, quantity)
#         self.size = size
#         self.material = material
#
#     def get_info(self):
#         base_info = super().get_info()
#         return f"{base_info}, Размер: {self.size}, Материал: {self.material}"
#
#
# class Book(Product):
#     def __init__(self, name, price, quantity, author, genre):
#         super().__init__(name, price, quantity)
#         self.author = author
#         self.genre = genre
#
#     def get_info(self):
#         base_info = super().get_info()
#         return f"{base_info}, Автор: {self.author}, Жанр: {self.genre}"
#
#
# class Order:
#     def __init__(self):
#         self.product = []
#         self.quantity = 0
#     def add_product(self, product,amount):
#         if amount <= 0:
#
#
#
#
#
#
#
# laptop = Electronic("Ноутбук", 50000, 2, 24)
# tshirt = Clothing("Футболка", 1000, 5, "M", "Хлопок")
# book_hp = Book("Гарри Поттер", 800, 1, "Дж. К. Роулинг", "Фэнтези")
#
#
# print(laptop)
# print(tshirt)
# print(book_hp)
