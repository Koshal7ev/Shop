# Электронная Корзина для Устройств

## Описание
Проект реализует **систему корзины для покупки электронных устройств** с использованием принципов **ООП и наследования**.  
Покупатели могут:
- Просматривать устройства (смартфоны, ноутбуки, планшеты)
- Добавлять их в корзину и указывать количество
- Удалять товары из корзины
- Оформлять покупку, уменьшая количество на складе

Каждое устройство имеет общие атрибуты: **название, цену, количество на складе, гарантию**, а также уникальные свойства в зависимости от типа.

---

## Типы устройств
| Тип      | Дополнительные атрибуты            | Методы                              |
|----------|----------------------------------|------------------------------------|
| Smartphone | screen_size, battery_life        | make_call(), install_app()          |
| Laptop     | ram_size, processor_speed        | run_program(), use_keyboard()       |
| Tablet     | screen_resolution, weight       | browse_internet(), use_touchscreen()|

---

## Классы

### Device (базовый)
- **Атрибуты:** name, price, stock, warranty_period  
- **Методы:** display_info(), apply_discount(), is_available(), reduce_stock(), __str__()

### Smartphone, Laptop, Tablet (наследники)
- Добавляют специфические атрибуты и методы  
- Переопределяют `display_info()` и `__str__()`

### Cart
- **Атрибуты:** items, total_price  
- **Методы:** add_device(), remove_device(), print_items(), checkout(), get_total_price()

---

## UML Class Diagram

    Device
 ----------------
 - name
 - price
 - stock
 - warranty_period
 ----------------
 + display_info()
 + apply_discount()
 + is_available()
 + reduce_stock()
 + __str__()
      ^
      |

---
