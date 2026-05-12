import json
with open("products.json", encoding="utf-8") as file:
    data = json.load(file)
name = input("Название: ")
price = int(input("Цена: "))
weight = int(input("Вес: "))
nal = input("В наличии? да/нет: ")
new = {
    "name": name,
    "price": price,
    "available": nal == "да",
    "weight": weight
}
data["products"].append(new)
with open("products.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=2)
for p in data["products"]:
    print("Название:", p["name"])
    print("Цена:", p["price"])
    print("Вес:", p["weight"])
    if p["available"]:
        print("В наличии")
    else:
        print("Нет в наличии!")
    print()