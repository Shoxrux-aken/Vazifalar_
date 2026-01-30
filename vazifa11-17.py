# 11
# yosh = int(input("Yoshingizni kiriting "))
# talaba = input("Talabamisiz ")

# talaba = talaba == "True"

# if yosh < 7:
#     print("Chipta bepul")
# elif yosh <= 18 or talaba:
#     print("Chipta 10 000 som")
# else:
#     print("Chipta 20 000 som")

# 12
# a = float(input("1-tomonni kiriting "))
# b = float(input("2-tomonni kiriting "))
# c = float(input("3-tomonni kiriting "))

# if a + b > c and a + c > b and b + c > a:
#     if a == b == c:
#         print("Teng tomonli")
#     elif a == b or a == c or b == c:
#         print("Teng yonli")
#     else:
#         print("Turli tomonli")
# else:
#     print("Bunday uchburchak mavjud emas")


# 13
# kun = input("Hafta kunini kiriting ")

# if kun == "shanba" or kun == "yakshanba":
#     print("Dam olish kuni")
# else:
#     print("Ish kuni")


# 14
# mevalar = ("olma", "banan", "anor", "uzum")
# meva = input("Meva nomini kiriting: ")

# if meva in mevalar:
#     print("Savatchada bor")
# else:
#     print("Yoq")


# 15
# sonlar = [3, 6, 9, 12, 15, 18]

# juftlar = []
# toqalar = []

# for son in sonlar:
#     if son % 2 == 0:
#         juftlar.append(son)
#     else:
#         toqalar.append(son)

# print(juftlar)
# print(toqalar)

# if len(juftlar) > len(toqalar):
#     print("Juftlar ustun")
# else:
#     print("Toqlar ustun")


# 16
# login = input("Login kiriting ")
# parol = input("Parol kiriting ")

# if login == "admin" and parol == "12345":
#     print("Xush kelibsiz")
# else:
#     print("xato")


# 17
# sonlar = [2, 3, 2, 5, 4, 2, 5, 3, 3]

# hisob = {}
# for son in sonlar:
#     if son in hisob:
#         hisob[son] += 1
#     else:
#         hisob[son] = 1

# max_soni = max(hisob.values())

# eng_kop = [son for son, count in hisob.items() if count == max_soni]

# if len(eng_kop) == 1:
#     print(eng_kop[0])
# else:
#     print("Eng kop uchraydigan sonlar kop")

