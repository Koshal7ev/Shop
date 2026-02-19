# --------------------------
# Основной класс устройства
# --------------------------
class Device:
    def __init__(self, name, price, stock, warranty_period):
        self.name = name
        self.price = price
        self.stock = stock
        self.warranty_period = warranty_period

    def display_info(self):
        print(f"Название: {self.name}, Цена: {self.price} руб., Остаток: {self.stock}, Гарантия: {self.warranty_period} мес.")

    def apply_discount(self, discount_percent):
        self.price = self.price * (1 - discount_percent / 100)

    def is_available(self, amount):
        return self.stock >= amount

    def reduce_stock(self, amount):
        if self.is_available(amount):
            self.stock -= amount
            return True
        else:
            return False

    def __str__(self):
        return f"{self.name} - {self.price} руб., Остаток: {self.stock}"


# --------------------------
# Смартфон
# --------------------------
class Smartphone(Device):
    def __init__(self, name, price, stock, warranty_period, screen_size, battery_life):
        super().__init__(name, price, stock, warranty_period)
        self.screen_size = screen_size
        self.battery_life = battery_life

    def display_info(self):
        super().display_info()
        print(f"Экран: {self.screen_size}\" | Аккумулятор: {self.battery_life}ч")

    def make_call(self):
        print(f"{self.name} совершает звонок...")

    def install_app(self):
        print(f"Устанавливается приложение на {self.name}...")

    def __str__(self):
        return f"{self.name} (смартфон) - {self.price} руб., Остаток: {self.stock}"


# --------------------------
# Ноутбук
# --------------------------
class Laptop(Device):
    def __init__(self, name, price, stock, warranty_period, ram_size, processor_speed):
        super().__init__(name, price, stock, warranty_period)
        self.ram_size = ram_size
        self.processor_speed = processor_speed

    def display_info(self):
        super().display_info()
        print(f"RAM: {self.ram_size}ГБ | Процессор: {self.processor_speed}ГГц")

    def run_program(self):
        print(f"{self.name} запускает программу...")

    def use_keyboard(self):
        print(f"Печатаем на {self.name}...")

    def __str__(self):
        return f"{self.name} (ноутбук) - {self.price} руб., Остаток: {self.stock}"


# --------------------------
# Планшет
# --------------------------
class Tablet(Device):
    def __init__(self, name, price, stock, warranty_period, screen_resolution, weight):
        super().__init__(name, price, stock, warranty_period)
        self.screen_resolution = screen_resolution
        self.weight = weight

    def display_info(self):
        super().display_info()
        print(f"Разрешение: {self.screen_resolution} | Вес: {self.weight}г")

    def browse_internet(self):
        print(f"{self.name} просматривает интернет...")

    def use_touchscreen(self):
        print(f"Используем сенсор {self.name}...")

    def __str__(self):
        return f"{self.name} (планшет) - {self.price} руб., Остаток: {self.stock}"


# --------------------------
# Корзина
# --------------------------
class Cart:
    def __init__(self):
        self.items = []  # [(device, quantity)]
        self.total_price = 0

    def add_device(self, device, amount):
        if device.is_available(amount):
            # Проверим, есть ли устройство уже в корзине
            for i, (d, qty) in enumerate(self.items):
                if d == device:
                    self.items[i] = (d, qty + amount)
                    self.total_price += device.price * amount
                    print(f"Добавлено {amount} шт. {device.name} в корзину.")
                    return
            # Если не было, добавляем новый
            self.items.append((device, amount))
            self.total_price += device.price * amount
            print(f"Добавлено {amount} шт. {device.name} в корзину.")
        else:
            print(f"Недостаточно {device.name} на складе!")

    def remove_device(self, device, amount):
        for i, (d, qty) in enumerate(self.items):
            if d == device:
                if amount >= qty:
                    self.total_price -= d.price * qty
                    self.items.pop(i)
                    print(f"{device.name} полностью удалён из корзины.")
                else:
                    self.items[i] = (d, qty - amount)
                    self.total_price -= d.price * amount
                    print(f"Удалено {amount} шт. {device.name} из корзины.")
                return
        print(f"{device.name} нет в корзине.")

    def get_total_price(self):
        return self.total_price

    def print_items(self):
        if not self.items:
            print("Корзина пуста.")
        else:
            print("Товары в корзине:")
            for device, qty in self.items:
                print(f"{device.name} - {qty} шт. - {device.price} руб. за шт.")
            print(f"Итого: {self.total_price} руб.")

    def checkout(self):
        for device, qty in self.items:
            if not device.is_available(qty):
                print(f"Недостаточно {device.name} на складе! Оформление невозможно.")
                return
        # Если всё доступно, уменьшаем количество на складе
        for device, qty in self.items:
            device.reduce_stock(qty)
        print("Покупка успешно оформлена! Чек:")
        self.print_items()
        self.items = []
        self.total_price = 0


# --------------------------
# Пример устройств
# --------------------------
devices = [
    Smartphone("iPhone 13", 80000, 5, 12, 6.1, 20),
    Smartphone("Samsung Galaxy S21", 70000, 8, 12, 6.2, 22),
    Laptop("MacBook Pro", 150000, 3, 24, 16, 3.2),
    Laptop("Dell XPS 13", 120000, 4, 24, 16, 3.0),
    Tablet("iPad Air", 60000, 6, 12, "2224x1668", 460),
    Tablet("Samsung Galaxy Tab", 55000, 5, 12, "2560x1600", 470),
    Smartphone("Xiaomi Mi 11", 50000, 10, 12, 6.81, 24),
    Laptop("HP Spectre x360", 130000, 2, 24, 16, 3.1),
    Tablet("Lenovo Tab P11", 35000, 7, 12, "2000x1200", 500),
    Smartphone("OnePlus 9", 45000, 9, 12, 6.55, 23),
    Laptop("Asus ZenBook", 110000, 3, 24, 16, 2.9),
    Tablet("Huawei MatePad", 40000, 4, 12, "2000x1200", 480),
    Smartphone("Google Pixel 6", 60000, 6, 12, 6.4, 22),
    Laptop("Acer Swift 3", 90000, 5, 24, 8, 2.8),
    Tablet("Samsung Galaxy Tab S7", 70000, 2, 12, "2560x1600", 500),
    Smartphone("Sony Xperia 5", 55000, 4, 12, 6.1, 21),
    Laptop("Lenovo ThinkPad X1", 140000, 2, 24, 16, 3.3),
    Tablet("iPad Mini", 50000, 5, 12, "2048x1536", 300),
    Smartphone("Oppo Find X3", 48000, 7, 12, 6.7, 24),
    Laptop("MSI Prestige 14", 130000, 3, 24, 16, 3.2),
]

# --------------------------
# Главный цикл программы
# --------------------------
cart = Cart()

while True:
    print("\nМеню:")
    print("1. Показать устройства")
    print("2. Показать корзину")
    print("3. Выйти")

    choice = input("Выберите опцию: ")

    if choice == "1":
        for idx, device in enumerate(devices):
            print(f"{idx+1}. {device}")
        print("0. Назад")
        sel = int(input("Выберите устройство, чтобы добавить в корзину: "))
        if sel == 0:
            continue
        if 1 <= sel <= len(devices):
            qty = int(input("Введите количество: "))
            cart.add_device(devices[sel-1], qty)
        else:
            print("Некорректный выбор.")

    elif choice == "2":
        cart.print_items()
        print("\n1. Удалить товар из корзины")
        print("2. Оформить покупку")
        print("0. Назад")
        sub_choice = input("Выберите действие: ")
        if sub_choice == "1":
            for idx, (device, qty) in enumerate(cart.items):
                print(f"{idx+1}. {device.name} - {qty} шт.")
            del_idx = int(input("Выберите товар для удаления: "))
            if 1 <= del_idx <= len(cart.items):
                del_qty = int(input("Введите количество для удаления: "))
                cart.remove_device(cart.items[del_idx-1][0], del_qty)
            else:
                print("Некорректный выбор.")
        elif sub_choice == "2":
            cart.checkout()
        elif sub_choice == "0":
            continue
        else:
            print("Некорректный выбор.")

    elif choice == "3":
        print("Выход из программы.")
        break
    else:
        print("Некорректный выбор. Попробуйте снова.")
