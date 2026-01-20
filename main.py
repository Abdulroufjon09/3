products = ["olma", "banan", "non", "sut", "shokolad"]

saved = []

prices = [2000, 3000, 5000, 4000, 7000]

while True:
    menyu = f"Ro'yhat \n"
    menyu += "1. savatga mahsulot qo‘shish\n"
    menyu += "2. Savatni ko‘rish\n"
    menyu += "3. To‘lov qilish\n"
    menyu += "4. Chiqish\n"
    print(menyu)
    choice = int(input("Tanlang: "))
    if choice == 1:
        for i in range(len(products)):
            print(f"{i}. {products[i]} : {prices[i]} so'm")
        choice_product = int(input("Mahsulotni tanlang: "))

        if choice_product < len(products):
            mahsulot = {
                "narx": prices[choice_product],
                "nomi": products[choice_product],
            }
            saved.append(mahsulot)
    elif choice == 2:
        print(saved)
    elif choice == 3:
        if len(saved) <= 0:
            print("Savat bo'sh")
        else:
            result = 0
            for i in saved:
                result += i["narx"]
            print(result)
    elif choice == 4:
        print("Savdo to'xtatildi")
        break