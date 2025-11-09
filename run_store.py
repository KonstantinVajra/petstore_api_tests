import requests

BASE_URL = "https://petstore.swagger.io/v2"

orders = [
    {"id": 1001, "petId": 1, "quantity": 1, "status": "placed", "complete": True},
    {"id": 1002, "petId": 2, "quantity": 2, "status": "approved", "complete": False}
]

def run_tests():
    print("=== ТЕСТЫ ДЛЯ PETSTORE /store ===\n")

    # === 1. СОЗДАНИЕ ЗАКАЗОВ ===
    print("🔹 1. Проверка создания заказов (POST /store/order)")
    for order in orders:
        resp = requests.post(f"{BASE_URL}/store/order", json=order)
        print(f"[POST] заказ {order['id']} → статус: {resp.status_code}")
        if resp.status_code == 200:
            print(f"✅ Успешно создан заказ ID={order['id']}\n")
        else:
            print(f"❌ Ошибка при создании заказа ID={order['id']}\n")

    # === 2. ПОЛУЧЕНИЕ ЗАКАЗОВ ===
    print("🔹 2. Проверка получения заказов (GET /store/order/{id})")
    for order in orders:
        resp = requests.get(f"{BASE_URL}/store/order/{order['id']}")
        print(f"[GET] заказ {order['id']} → статус: {resp.status_code}")
        if resp.status_code == 200:
            print(f"✅ Заказ ID={order['id']} успешно найден\n")
        else:
            print(f"❌ Заказ ID={order['id']} не найден\n")

    # === 3. НЕГАТИВНЫЕ ТЕСТЫ ===
    print("⚠️ 3. Негативные тесты")
    print("Проверка получения несуществующего заказа (GET /store/order/9999999)")
    resp_bad = requests.get(f"{BASE_URL}/store/order/9999999")
    print(f"[GET] несуществующий заказ → статус: {resp_bad.status_code}")
    if resp_bad.status_code == 404:
        print("✅ Ожидаемое поведение: заказ не найден (404)\n")
    else:
        print(f"❌ Неожиданный ответ: {resp_bad.status_code}\n")

    # === 4. УДАЛЕНИЕ ЗАКАЗОВ ===
    print("🔹 4. Проверка удаления заказов (DELETE /store/order/{id})")
    for order in orders:
        resp = requests.delete(f"{BASE_URL}/store/order/{order['id']}")
        print(f"[DELETE] заказ {order['id']} → статус: {resp.status_code}")
        if resp.status_code in (200, 202):
            print(f"✅ Заказ ID={order['id']} успешно удалён\n")
        else:
            print(f"❌ Ошибка при удалении заказа ID={order['id']}\n")

    print("=== ТЕСТЫ ЗАКОНЧЕНЫ ===")

if __name__ == "__main__":
    run_tests()
