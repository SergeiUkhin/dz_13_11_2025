import json
from dataclasses import dataclass, asdict
from typing import List


# 1. Датакласи


@dataclass
class Address:
    city: str
    street: str
    house: str
    zip_code: str


@dataclass
class OrderItem:
    name: str
    price: float
    quantity: int


@dataclass
class UserOrder:
    user_id: int
    username: str
    address: Address
    items: List[OrderItem]



# 2. Створення списку UserOrder


orders = [
    UserOrder(
        user_id=1,
        username="sergey",
        address=Address("Kyiv", "Shevchenka", "12A", "01001"),
        items=[
            OrderItem("Laptop", 35000.0, 1),
            OrderItem("Mouse", 500.0, 2)
        ]
    ),
    UserOrder(
        user_id=2,
        username="andriy",
        address=Address("Lviv", "Franko", "22B", "79000"),
        items=[
            OrderItem("Keyboard", 1200.0, 1)
        ]
    )
]


# 3. Серіалізація в JSON


def encode_orders(orders_list):
    return [asdict(order) for order in orders_list]

json_data = json.dumps(encode_orders(orders), indent=4)

# Зберегти у файл
with open("orders.json", "w", encoding="utf-8") as f:
    f.write(json_data)

print(" Дані збережено у файл orders.json")



# 4. Десеріалізація JSON → UserOrder


def decode_orders(data: list) -> List[UserOrder]:
    decoded = []
    for user_order in data:
        address_data = user_order["address"]
        items_data = user_order["items"]

        address = Address(**address_data)
        items = [OrderItem(**item) for item in items_data]

        decoded.append(
            UserOrder(
                user_id=user_order["user_id"],
                username=user_order["username"],
                address=address,
                items=items
            )
        )
    return decoded


# Прочитати файл
with open("orders.json", "r", encoding="utf-8") as f:
    loaded_json = json.load(f)

decoded_orders = decode_orders(loaded_json)


# 5. Вивід кожного об’єкта


for order in decoded_orders:
    print(order)
print()
