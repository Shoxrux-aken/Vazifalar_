#misollar
# 1
# Menyu taom va narh juftligi (kamida 10 ta element)
# menu = {
#     "somsa": 8000,
#     "non": 4000,
#     "shashlik": 15000,
#     "osh": 20000,
#     "manti": 25000,
#     "kola":16000,
#     "choy":9000
# }
#
# print("3 ta taom buyurtma qiling.")
#
# buyurtma = []
# for i in range(1, 4):
#     ovqat = input(f"{i}-taom ")
#     buyurtma.append(ovqat)
#
#
# for ovqat in buyurtma:
#     if ovqat in menu:
#         print(f"{ovqat.capitalize()} {menu[ovqat]} so'm")
#     else:
#         print(f"Kechirasiz, bizda {ovqat} yo'q.")

# 2
# Davlat va poytaxtlari lug'ati
# davlatlar_royhati = {
#     "Ozbekiston": "Toshkent shahri",
#     "Rossiya": "Moskva shahri",
#     "AQSh": "Washington D.C. shahri",
#     "Xitoy": "Pekin shahri",
#     "Kazaxstan": "Almata shahri",
#     "Fransiya": "Parij shahri"
# }
#
# davlat = input("Qaysi davlatning poytaxtini kerak ").strip()
#
# if davlat in davlatlar_royhati:
#     print(f"{davlat}ning poytaxti {davlatlar_royhati[davlat]}")
# else:
#     print("bunaqa davlat yo'q")

#
# 3
# Davlatlar va poytaxtlari lug'ati
# davlatlar = {
#     "AQSH": "Washington D.C.",
#     "ITALIYA": "Rim",
#     "MALAYZIYA": "Kuala-Lumpur",
#     "O'ZBEKISTON": "Toshkent",
#     "QIRG'IZISTON": "Bishkek",
#     "QOZOG'ISTON": "Nursulton",
#     "ROSSIYA": "Moskva",
#     "SINGAPUR": "Sungapur",
#     "TOJIKISTON": "Dushanbe"
# }
#
#
# print("Dunyo davlatlari:")
# for davlatt in sorted(davlatlar.keys()):
#     print(davlatt)
#
# print("\nDavlatlarning poytaxtlari:")
# for poytaxt in sorted(davlatlar.values()):
#     print(poytaxt)

#
# 4
# Python izohli lug'ati
# python_lugat = {
#     "Float": "Onlik son",
#     "For": "Biror amalni qayta-qayta bajarish tsikli",
#     "If": "Shartlarni tekshirish operatori",
#     "Integer": "Butun son",
#     "List": "Tartiblangan va ozgaruvchan royxat",
# }
#
# for kalit in sorted(python_lugat):
#     print(f"{kalit} - {python_lugat[kalit]}")