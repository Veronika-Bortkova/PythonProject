# 1) Створити файл email.txt та наповнити його інформацію наступного формату (використайте для цього ШІ).
#
# 9d3dc7094d3dcb31ffe2960ad891dd04 34hrap@gmail.com
#
# ec4f2883e9eb74770d02b30f06659a5f tele_nat@mail.i
#
# 44ab3c993daee2a9655925d53fbdd7bf telepaev.sn@gmail.com
#
# ….
#
# ваша задача:  записати в новий файл тільки email’ /-ли з доменом gmail.com
from hmac import new
from os.path import join


# try:
#     with open("email.txt", "w") as file:
#         file.write("3a8f91c2d4e5b60718293a4b5c6d7e8f liam.turner91@gmail.com\n8c7e6d5b4a3f2e1d0c9b8a7f6e5d4c3b chloe_bennett@yahoo.com\n1f2e3d4c5b6a79887766554433221100 noah.carter84@outlook.com\n9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d ava_mitchell@gmail.com\n4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b mason.perez77@proton.me\n7d8e9f0a1b2c3d4e5f6a7b8c9d0e1f2a isabella_roberts@icloud.com\n2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f logan.campbell@ukr.net\n6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e mia_phillips95@gmail.com\n0a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d lucas.evans80@yahoo.co.uk\n5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b harper_edwards@gmx.com\nb1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6 elijah.collins@zoho.com\ne4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9 amelia_stewart88@gmail.com\n9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a james.sanchez@i.ua\n3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e80 evelyn_morris@aol.com\n8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d benjamin.rogers@meta.ua\nd5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0 abigail_reed93@gmail.com\n2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c henry.cook75@web.de\n7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2e emily_morgan@outlook.com\n4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e alexander.bell@icloud.com\nc0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5 ella_murphy86@proton.me\n")
#
#
# except Exception as e:
#     print(e)
#
# try:
#     with open("email.txt", "r") as file:
#        arr_email =  file.readlines()
#        email_gmail = [i for i in arr_email if "gmail.com" in i]
#        data = "\n".join(email_gmail)
#
# except Exception as e:
#     print(e)
#
# try:
#     with open("gmail.txt", "w") as file:
#         file.write(data)
# except Exception as e:
#     print(e)



# #Решение от преподавателя (у меня был неправильно формат забит)
# try:
#     with open("text_dz_4_1.txt") as file_source, open("mails_2.txt", "w") as file_result:
#         for line in file_source:
#             email = line.split()[-1]
#             if email.endswith("gmail.com"):
#                 # file_result.write(f"{email}\n")
#                 #можно записывать в файл спомощью принта - он сам добавляет перенос строки
#                 print(email, file=file_result)
#
# except Exception as e:
#     print(e)




# 2) Створити записну книжку покупок:
#
# – у покупки повинна бути id, назва і ціна
#
# – всі покупки зберігаємо в файлі

# з функціоналу:
#
#  * вивід всіх покупок
#
#  * має бути змога додавати покупку в книгу
#
# * має бути змога шукати по будь-якому полю покупку
#
# * має бути змога показати найдорожчу покупку
#
# * має бути можливість видаляти покупку по id
#
# (ну і меню на це все)



# class Purchase:
#     def __init__(self, id, name, price):
#         self.id = id
#         self.name = name
#         self.price = price
#         # self.write_notebook()
#
#     def write_notebook (self):
#         recording = f"id: {self.id}, name: {self.name}, price: {self.price}\n"
#         try:
#             with open("notebook.txt", "a", encoding="utf-8") as file:
#                 file.write(recording)
#         except Exception as e:
#             print(e)
#
#     @classmethod
#     def get_notebook(cls):
#         try:
#             with open("notebook.txt", encoding="utf-8") as file:
#               content = file.read()
#               print(content)
#               return content
#         except Exception as e:
#             print(e)
#
#     @classmethod
#     def search(cls, key, value):
#         found = []
#         try:
#             with open("notebook.txt", encoding="utf-8") as file:
#                 for i in file:
#                     arr_str = (i.strip()).split(",")
#                     for j in arr_str:
#                         j = j.strip()
#                         if j.startswith(key) and j.split(":")[-1].strip() == str(value):
#                             print(i.strip())
#                             found.append(i.strip())
#
#         except Exception as e:
#             print(e)
#         return ("\n").join(found)
#
#     @classmethod
#     def max_price(cls):
#         try:
#             with open("notebook.txt", encoding="utf-8") as file:
#                 max_price = 0
#                 found = []
#                 for i in file:
#                     if not i.strip():
#                         continue
#                     current_max = (int((i.split("price:")[-1]).strip()))
#                     if current_max>max_price:
#                         found = []
#                         found.append(i.strip())
#                         max_price = current_max
#
#                     elif current_max>=max_price:
#                         found.append(i.strip())
#                         max_price = current_max
#
#                 print("\n".join(found))
#         except Exception as e:
#             print(e)
#         return "\n".join(found)







#вариант с джейсоном
            # 2) Створити записну книжку покупок:
#
            # – у покупки повинна бути id, назва і ціна
#
            # – всі покупки зберігаємо в файлі

            # з функціоналу:
#
            #  * вивід всіх покупок
#
            #  * має бути змога додавати покупку в книгу
#
            # * має бути змога шукати по будь-якому полю покупку
#
            # * має бути змога показати найдорожчу покупку
#
            # * має бути можливість видаляти покупку по id
#
# (ну і меню на це все)

import json
from random import choice


# class Purchase:
#     def __init__(self, id, name, price):
#         self.id = id
#         self.name = name
#         self.price = price
#
#     def write_notebook(self):
#         try:
#             with open("notebook2.json", "r") as file:
#                 arr_record = json.load(file)
#
#         except (FileNotFoundError, json.JSONDecodeError):
#             arr_record = []
#
#         arr_record.append(self.__dict__)
#         try:
#             with open("notebook2.json", "w") as n_file:
#                 json.dump(arr_record, n_file, indent=4, ensure_ascii=False)
#         except Exception as e:
#             print(e)
#
#     @staticmethod
#     def get_notebook():
#         all_purchases = []
#         try:
#             with open("notebook2.json", "r") as file:
#                 all_purchases = json.load(file)
#                 # all_purchases_str ="\n".join(str(all_purchases))
#                 print(all_purchases)
#         except Exception as e:
#             print(all_purchases)
#         return all_purchases
#
#     @staticmethod
#     def  search(key, value):
#         foound = []
#         try:
#             with open("notebook2.json", "r") as file:
#                 all_purchases = json.load(file)
#                 if all_purchases:
#                     for purchase in all_purchases:
#                         for key_P, value_P in purchase.items():
#                             if key_P == str(key) and value_P == value:
#                                 foound.append(purchase)
#             print(foound)
#         except Exception as e:
#             print(e)
#         return foound
#
#     @staticmethod
#     def max_price():
#         max_price = []
#         try:
#             with open("notebook2.json", "r") as file:
#                 all_purchases = json.load(file)
#                 if all_purchases:
#                     max_price.append(all_purchases[0])
#                     for purchas in all_purchases[1:]:
#                         if purchas.get("price") > max_price[0]["price"]:
#                            max_price = []
#                            max_price.append(purchas)
#                         elif purchas.get("price") == max_price[0]["price"]:
#                            max_price.append(purchas)
#                 print(max_price)
#         except Exception as e:
#             print(e)
#         return max_price
#
#     @staticmethod
#     def del_purchas(id):
#         new_all_purchases = []
#         try:
#             with open("notebook2.json", "r") as file:
#                 all_purchases = json.load(file)
#                 if all_purchases:
#                     new_all_purchases = [i for i in all_purchases if i.get("id") != id]
#             print(new_all_purchases)
#         except Exception as e:
#             print(e)
#         try:
#             with open("notebook2.json", "w") as file:
#                 json.dump(new_all_purchases, file, indent=4, ensure_ascii=False)
#         except  Exception as e:
#             print(e)
#         return new_all_purchases
#
# print("__Записная книжка покупок__")
# print("\n--- ЗАПИСНАЯ КНИЖКА ПОКУПОК ---")
# print("1. Вывести все покупки")
# print("2. Добавить покупку")
# print("3. Найти покупку по полю")
# print("4. Показать самую дорогую покупку")
# print("5. Удалить покупку по id")
# print("0. Выход")
#
# while True:
#     choice1 = input("Выберите действие ")
#
#     match choice1:
#         case "0":
#             print("Вы вышли из программы")
#             break
#         case "1":
#             Purchase.get_notebook()
#         case "2":
#             id = int(input("Введите id "))
#             name = input("Введите название ")
#             price = int(input("Введите цену "))
#             perch = Purchase(id,name,price)
#             perch.write_notebook()
#         case "3":
#             choice2 = input("Введите по какому критерию ищем (введите слово id или слово price или слово name )")
#             choice2_value = input("Введите значение искомого параметра ")
#             if choice2 == "name":
#                 Purchase.search(choice2, choice2_value)
#             else:
#                 Purchase.search(choice2, int(choice2_value))
#         case "4":
#             Purchase.max_price()
#
#         case "5":
#             id_choice = input("Введите номер покупки для удаления ")
#             Purchase.del_purchas(int(id_choice))
#         case _:
#             print("Выберите число из меню")











# pur1 = Purchase(1, "box", 500)
# pur2 = Purchase(2, "pen", 70)
# pur3 = Purchase(3, "bread", 47)
# pur4 = Purchase(4, "bread", 80)
# pur5 = Purchase(5, "chees", 70)
# pur7 = Purchase(7, "pensil", 500)
# pur1.write_notebook()
# pur2.write_notebook()
# pur3.write_notebook()
# pur4.write_notebook()
# pur5.write_notebook()
# pur7.write_notebook()
# # Purchase.get_notebook()
# # Purchase.search("name", "bread")
# # Purchase.search("id",7)
# # Purchase.search("id", 8)
# # Purchase.max_price()
# # Purchase.del_purchas(1)
# # Purchase.del_purchas(4)



# Purchase.search("name", "bread")
# Purchase.search("id", 7)
# Purchase.search("price", 500)
# Purchase.max_price()


#########################################################################################################

#Є ось такий список:

data = [

    [

        {"id": 1110, "field": {}},

        {"id": 1111, "field": {}},

        {"id": 1112, "field": {}},

        {"id": 1113, "field": {}},

        {"id": 1114, "field": {}},

        {"id": 1115, "field": {}},

    ],

    [

        {"id": 1110, "field": {}},

        {"id": 1120, "field": {}},

        {"id": 1122, "field": {}},

        {"id": 1123, "field": {}},

        {"id": 1124, "field": {}},

        {"id": 1125, "field": {}},

    ],

    [

        {"id": 1130, "field": {}},

        {"id": 1131, "field": {}},

        {"id": 1122, "field": {}},

        {"id": 1132, "field": {}},

        {"id": 1133, "field": {}},

    ]

]

#потрібно брати по черзі з кожного списку id і класти в список res.  Якщо таке значення вже є в результуючому списку, то брати наступне з того ж підсписку

lists = [sub.copy() for sub in data]
# res = []
#
# while any(lists):  # работает, пока в списках есть элементы; как только пусто — сам остановится!:Функция any(lists) заглядывает внутрь и возвращает True, только если хотя бы один из внутренних списков еще не пустой. Как только все три стали [], any(lists) возвращает False, и цикл останавливается.
#     for value1 in lists:
#         while value1:
#             value2 = value1.pop(0)
#             if value2["id"] not in res:
#                 res.append(value2["id"])
#                 break



# print(res)#[1110, 1120, 1130, 1111, 1122, 1131, 1112, 1123, 1132, 1113, 1124, 1133, 1114, 1125, 1115]


lists = [sub.copy() for sub in data]
res = []

while any(lists):
    for i in lists:
        while i:
            carrent = i.pop(0)
            if carrent["id"] not in res:
                res.append(carrent["id"])
                break

print(res)

def cut(arr):
    res1 = []
    gens = [(i["id"] for i in item if i["id"] not in res1) for item in arr]
    while gens:
        gen = gens.pop(0)
        try:
            res1.append(next(gen))
            gens.append(gen)
        except StopIteration:
            pass
    return res1

print(cut(data))

d = [10,20]
gen_ex = [x for x in d]
d[0] = 30
print(gen_ex)
print(d)