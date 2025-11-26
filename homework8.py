# List yarating va unga bir necha sonlar qo'shing va shu listdagi eng katta sonni aniqlang.
# raqamlar = [10, 25, 5, 40, 15]
# print("Eng katta son:", max(raqamlar))

# Yuqoridagi listning eng kichik elementini toping.
# raqamlar = [10, 25, 5, 40, 15]
# print("Eng kichik son:", min(raqamlar))

# Biror bo'sh bo'lmagan list yarating va shu listga foydalanuvchi kiritgan raqamni listning o'rtasiga qo'shib qo'ying. 
# Agar list da elementlar soni toq bo'lsa o'rtadagi indexdan bitta oldinga element qo'shing.
# Misol uchun: [1,2,3,4] -> [1,2,10,3,4] yoki [1,2,3] -> [1,10,2,3]
# data = [1, 2, 3, 4]
# son = int(input("O'rtaga qo'shish uchun son: "))
# orta_index = len(data) // 2
# data.insert(orta_index, son)
# print("Natija:", data)

# Biror bo'sh bo'lmagan list yarating va shu listga foydalanuvchidan malumot oling va shu malumontni listning oxirga qo'shing.
# data = [6, 25, 91, 23]
# n = int(input("Oxiriga qo'shish uchun son: "))
# data.append(n)
# print("Natija:", data)

# Biror bo'sh bo'lmagan list yarating va shu listga foydalanuvchidan malumot oling va shu malumontni listning boshiga qo'shing.
# data = [6, 25, 91, 23]
# n = int(input("Boshiga qo'shish uchun son: "))
# data.insert(0, n)
# print("Natija:", data)

# Uzunligi 4 dan kam bo'lmagan list yarating va shu listga foydalanuvchidan ikkita malumot oling.
# Birinchi malumotni listning boshiga, ikkinchi malumotni listning oxiriga qo'shing.
# Ekranga shu listning boshidagi 2 ta va oxiridagi 2 ta elementni birlashtirib ekranga chiqaring.
# ls = [10, 20, 30, 40, 50]
# boshiga = int(input("Boshiga qo'shish uchun: "))
# oxiriga = int(input("Oxiriga qo'shish uchun: "))
# ls.insert(0, boshiga)
# ls.append(oxiriga)
# yangi_list = ls[:2] + ls[-2:]
# print("Natija:", yangi_list)

# Bizda list berilgan va shu listda 1 dan 9 gacha bo'lgan son bor faqat bitta son tushib qolgan.
# Shu tushib qolgan raqamni topadigan dastur tuzing.
# ls = [1, 2, 3, 4, 5, 7, 8, 9] 
# jami = 45
# bor_summa = sum(ls)
# yoq_son = jami - bor_summa
# print("Tushib qolgan son:", yoq_son)

