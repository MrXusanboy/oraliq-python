# 1. Butun son berilgan agar son musbat bo’lsa qiymat 1ga oshirilsin aks xolda o’zgartirilmasin. Hosil bo’lgan sonni ekranga chiqaruvchi dastur tuzing.
# a = int(input("son: "))
# if a > 0:
#     a = a + 1
# print("Natija:", a)

# 2. Uchta son berilgan shularning orasida eng kattasini aniqlovchi dastur tuzing.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# print("Eng kattasi:", max(a, b, c))

# 3. Uchta butun son berilgan shular orasida nechta butun son borligini aniqlovchi dastur tuzing.
# (Izoh: Odatda bu masalada "nechta musbat son bor" deb so'raladi, shunga moslab yozdim)
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# sanoq = 0
# if a > 0:
#     sanoq = sanoq + 1
# if b > 0:
#     sanoq = sanoq + 1
# if c > 0:
#     sanoq = sanoq + 1
# print("Musbat sonlar soni:", sanoq)

# 4. Berilgan sonni juft yoki toq son ekanligini topuvchi dastur tuzing.
# son = int(input("son: "))
# if son % 2 == 0:
#     print("Juft son")
# else:
#     print("Toq son")

# if else 2
# 1. Butun son berilgan agar son musbat bo’lsa qiymat 1ga oshirilsin aks xolda o’zgartirilmasin.
# a = int(input("son: "))
# if a > 0:
#     a = a + 1
# print("Natija:", a)

# 2. Uchta son berilgan shularning orasida eng kattasini aniqlovchi dastur tuzing.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# print("Eng kattasi:", max(a, b, c))

# 3. Uchta butun son berilgan shular orasida nechta butun (musbat) son borligini aniqlovchi dastur tuzing.
# Izoh: Bu turdagi masalalarda odatda musbat sonlar sanaladi.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# sanoq = 0
# if a > 0:
#     sanoq = sanoq + 1
# if b > 0:
#     sanoq = sanoq + 1
# if c > 0:
#     sanoq = sanoq + 1
# print("Musbat sonlar soni:", sanoq)

# 4. Berilgan sonni juft yoki toq son ekanligini topuvchi dastur tuzing.
# son = int(input("son: "))
# if son % 2 == 0:
#     print("Juft son")
# else:
#     print("Toq son")



# if else amaliyot
# if1. Butun son berilgan. Agar, berilgan son musbat bo'lsa, 1 ga oshirilsin, aks holda o'zgartirilmasin. Hosil bo'lgan sonni ekranga chiqaruvchi programma tuzilsin.
# a = int(input("a: "))
# if a > 0:
#     a = a + 1
# print("Natija:", a)

# if2. Butun son berilgan. Agar, berilgan son musbat bo'lsa, 1 ga oshiring, aks holda 2 ga kamaytiring. Hosil bo'lgan sonni ekranga chiqaruvchi programma tuzilsin.
# a = int(input("a: "))
# if a > 0:
#     a = a + 1
# else:
#     a = a - 2
# print("Natija:", a)

# if3. Butun son berilgan. Agar, berilgan son musbat bo'lsa, 1 ga oshiring, agar manfiy bo'lsa 2 ga kamaytiring. Agar 0 ga teng bo'lsa, 10 ni o'zlashtirsin.
# a = int(input("a: "))
# if a > 0:
#     a = a + 1
# elif a < 0:
#     a = a - 2
# else:
#     a = 10
# print("Natija:", a)

# if4. Uchta butun son berilgan. Shu sonlar orasidan nechta musbat son borligini aniqlovchi programma tuzilsin.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# sanoq = 0
# if a > 0: sanoq += 1
# if b > 0: sanoq += 1
# if c > 0: sanoq += 1
# print("Musbatlar soni:", sanoq)

# if5. Uchta butun son berilgan. Shu sonlar orasidan nechta musbat va manfiy son borligini aniqlovchi programma tuzilsin.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# musbat = 0
# manfiy = 0
# if a > 0: musbat += 1
# elif a < 0: manfiy += 1
# if b > 0: musbat += 1
# elif b < 0: manfiy += 1
# if c > 0: musbat += 1
# elif c < 0: manfiy += 1
# print("Musbat:", musbat, "Manfiy:", manfiy)

# if6. Ikkita butun son berilgan. Shu sonlarning kattasini aniqlovchi programma tuzilsin.
# a = int(input("a: "))
# b = int(input("b: "))
# if a > b:
#     print("Kattasi:", a)
# else:
#     print("Kattasi:", b)

# if7. Ikkita butun son berilgan. Shu sonlarning kichigini tartib raqamini aniqlovchi programma tuzilsin.
# a = int(input("a (1-son): "))
# b = int(input("b (2-son): "))
# if a < b:
#     print("Kichigining tartib raqami: 1")
# else:
#     print("Kichigining tartib raqami: 2")

# if8. Ikkita butun son berilgan. Shu sonlarning avval kattasini keyin kichigini ekranga chiqaruvchi programma tuzilsin.
# a = int(input("a: "))
# b = int(input("b: "))
# if a > b:
#     print(a, b)
# else:
#     print(b, a)

# if9. A va B haqiqiy sonlari beringan. Shu sonlarni shunday o'zgartirish kerakki, A son kichik B son katta bo'lsin.
# a = float(input("A: "))
# b = float(input("B: "))
# if a > b:
#     a, b = b, a
# print("A:", a, "B:", b)

# if10. A va B butun sonlari berilgan. Agar o'zgaruvchilar o'zaro teng bo'lmasa, A va B o'zgaruvchilari ularning yig'indisini o'zlashtirsin. Agar teng bo'lsa, 0 ni o'zlashtirsin.
# a = int(input("A: "))
# b = int(input("B: "))
# if a != b:
#     yigindi = a + b
#     a = yigindi
#     b = yigindi
# else:
#     a = 0
#     b = 0
# print("A:", a, "B:", b)

# if11. A va B butun sonlari berilgan. Agar o'zgaruvchilar o'zaro teng bo'lmasa, A va B bu sonlarning kattasini o'zlashtirsin. Agar teng bo'lsa, 0 ni o'zlashtirsin.
# a = int(input("A: "))
# b = int(input("B: "))
# if a != b:
#     katta = max(a, b)
#     a = katta
#     b = katta
# else:
#     a = 0
#     b = 0
# print("A:", a, "B:", b)

# if12. Uchta son berilgan. Shu sonlarning kichigini aniqlovchi programma tuzilsin.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# print("Eng kichigi:", min(a, b, c))

# if13. Uchta son berilgan. Shu sonlarni o'ratachasi (ya'ni katta va kichik sonlar orasidagi son) ni aniqlovchi programma tuzilsin.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# ortacha = (a + b + c) - max(a, b, c) - min(a, b, c)
# print("O'rtadagi son:", ortacha)

# if14. Uchta son berilgan. Shu sonlarni avval kichigini keyin kattasini ekranga chiqaruvchi programma tuzilsin.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# print("Kichigi:", min(a, b, c))
# print("Kattasi:", max(a, b, c))

# if15. Uchta son berilgan. Shu sonlarning yig'indisi eng katta bo'ladigan ikkitasini ekranga chiqaruvchi programma tuzilsin.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# kichik = min(a, b, c)
# if a == kichik:
#     print(b, c)
# elif b == kichik:
#     print(a, c)
# else:
#     print(a, b)

# if16. A, B, C haqiqiy sonlari berilgan. Agar berilgan sonlar o'sish tartibida berilgan bo'lsa, sonlarni ikkilantiring, aks holda sonlarni ishorasi o'zgartirilsin.
# a = float(input("A: "))
# b = float(input("B: "))
# c = float(input("C: "))
# if a < b < c:
#     a = a * 2
#     b = b * 2
#     c = c * 2
# else:
#     a = -a
#     b = -b
#     c = -c
# print(a, b, c)

# if17. A, B, C haqiqiy sonlari berilgan. Agar berilgan sonlar o'sish yoki kamayish tartibida berilgan bo'lsa, sonlarni ikkilantiring, aks holda sonlarni ishorasi o'zgartirilsin.
# a = float(input("A: "))
# b = float(input("B: "))
# c = float(input("C: "))
# if (a < b < c) or (a > b > c):
#     a *= 2
#     b *= 2
#     c *= 2
# else:
#     a = -a
#     b = -b
#     c = -c
# print(a, b, c)


# file 1
# 1. Uchta son berilgan ular orasida eng kattasini aniqlovchi dastur tuzing.
# a = int(input("1-son: "))
# b = int(input("2-son: "))
# c = int(input("3-son: "))
# print("Eng kattasi:", max(a, b, c))

# 2. Yil berilgan. Kabisa yili yoki yo‘qligini aniqlang.
# yil = int(input("Yilni kiriting: "))
# if (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0):
#     print("Kabisa yili")
# else:
#     print("Kabisa yili emas")

# 3. 0 dan 100 gacha bo‘lgan baho berilgan. Bahoni harfga aylantiring.
# baho = int(input("Bahoni kiriting (0-100): "))
# if baho >= 90:
#     print("A")
# elif baho >= 80:
#     print("B")
# elif baho >= 70:
#     print("C")
# elif baho >= 60:
#     print("D")
# else:
#     print("F")

# 4. Harorat berilgan. 20 dan yuqori bo‘lsa "Yoz", aks holda "Qish"
# temp = float(input("Haroratni kiriting: "))
# if temp > 20:
#     print("Yoz fasli")
# else:
#     print("Qish fasli")

# 5. Haftaning kunini raqam bo‘yicha chiqarish (1-7)
# kun = int(input("Kun raqamini kiriting (1-7): "))
# if kun == 1: print("Dushanba")
# elif kun == 2: print("Seshanba")
# elif kun == 3: print("Chorshanba")
# elif kun == 4: print("Payshanba")
# elif kun == 5: print("Juma")
# elif kun == 6: print("Shanba")
# elif kun == 7: print("Yakshanba")
# else: print("Noto‘g‘ri raqam")

# 6. Telefon raqami operatorini aniqlash (9 xonali)
# tel = input("Telefon raqamini kiriting: ")
# if tel.startswith("9") and len(tel) == 9:
#     print("Beeline")
# elif tel.startswith("8"):
#     print("Ucell")
# elif tel.startswith("7"):
#     print("UzMobile")
# else:
#     print("Noma'lum operator")

# 7. Oy raqamiga qarab fasl aniqlash
# oy = int(input("Oy raqamini kiriting (1-12): "))
# if oy in [12, 1, 2]:
#     print("Qish")
# elif oy in [3, 4, 5]:
#     print("Bahor")
# elif oy in [6, 7, 8]:
#     print("Yoz")
# else:
#     print("Kuz")

# 8. Imtihon natijasiga qarab ball chiqarish
# ball = int(input("Ballni kiriting: "))
# if ball >= 80:
#     print("A'lo")
# elif ball >= 60:
#     print("Yaxshi")
# elif ball >= 40:
#     print("Qoniqarli")
# else:
#     print("Qoniqarsiz")

# 9. Xarid summasiga qarab chegirma
# summa = float(input("Xarid summasini kiriting: "))
# if summa > 100000:
#     print("10% chegirma")
# elif summa >= 50000:
#     print("5% chegirma")
# else:
#     print("chegirma mavjud emas")

# 10. Tezlik nazorati
# tezlik = int(input("Tezlikni kiriting: "))
# if tezlik > 60:
#     print("Tezlikni kamaytiring")
# elif tezlik >= 40:
#     print("Tezlik mos")
# else:
#     print("Tezlashishingiz mumkin")

# 1-masala. Bola voyaga yetganmi?
# yosh = int(input("Yoshingizni kiriting: "))
# if yosh >= 18:
#     print("voyaga yetgan")
# else:
#     print("voyaga yetmagan")

# 2-masala. Talaba bahosi (2-5)
# bahosi = int(input("Bahoni kiriting: "))
# if bahosi == 5:
#     print("a'lo")
# elif bahosi == 4:
#     print("yaxshi")
# elif bahosi == 3:
#     print("qoniqarli")
# elif bahosi == 2:
#     print("qoniqarsiz")
# else:
#     print("Noto‘g‘ri baho")

# 3-masala. Oy raqamiga qarab fasl
# oy = int(input("Oy raqamini kiriting: "))
# if oy == 12 or oy == 1 or oy == 2:
#     print("Qish fasli")
# elif 3 <= oy <= 5:
#     print("Bahor fasli")
# elif 6 <= oy <= 8:
#     print("Yoz fasli")
# else:
#     print("Kuz fasli")

# 4-masala. Havo harorati
# harorat = float(input("Havo haroratini kiriting: "))
# if harorat > 30:
#     print("havo issiq")
# elif harorat > 15:
#     print("havo iliq")
# else:
#     print("havo sovuq")

# 5-masala. Hujjat muddati
# kunlar = int(input("Necha kun o‘tdi? "))
# if kunlar > 5:
#     print("hujjat amal qilish muddati tugadi")
# else:
#     print("hujjat amalda")

# 6-masala. To‘lov usuli
# tolov = input("To‘lov usuli (naqt/karta): ")
# if tolov == "naqt":
#     summa = input("Summani kiriting: ")
#     print("To‘lov qabul qilindi")
# elif tolov == "karta":
#     parol = input("Parolni kiriting: ")
#     print("Karta orqali to‘lov")
# else:
#     print("Noto‘g‘ri usul")

# 7-masala. Baho harfga
# baho = int(input("Bahoni kiriting: "))
# if baho > 90:
#     print("A")
# elif baho >= 80:
#     print("B")
# elif baho >= 70:
#     print("C")
# elif baho >= 60:
#     print("D")
# else:
#     print("F")

# 8-masala. Yoshni tekshirish
# yosh = int(input("Yoshingiz: "))
# if yosh >= 18:
#     print("Kattalar")
# else:
#     print("Bolalar")

# 37-masala. Musbat, manfiy yoki nol
# son = int(input("Son kiriting: "))
# if son > 0:
#     print("Musbat")
# elif son < 0:
#     print("Manfiy")
# else:
#     print("Bu nol")

# 38-masala. Juft yoki toq
# son = int(input("Son kiriting: "))
# if son % 2 == 0:
#     print("Juft son")
# else:
#     print("Toq son")

# 39-masala. Yosh guruhlash
# yosh = int(input("Yoshingizni kiriting: "))
# if yosh <= 12:
#     print("Bolalar")
# elif yosh <= 19:
#     print("O‘smirlar")
# else:
#     print("Kattalar")

# 40-masala. Bahoni harfga
# baho = int(input("Bahoni kiriting: "))
# if baho >= 90:
#     print("A")
# elif baho >= 80:
#     print("B")
# elif baho >= 70:
#     print("C")
# elif baho >= 60:
#     print("D")
# else:
#     print("F")

# 41-masala. Oy bo‘yicha mavsum
# oy = int(input("Oy raqamini kiriting: "))
# if oy in [12,1,2]:
#     print("Qish")
# elif oy in [3,4,5]:
#     print("Bahor")
# elif oy in [6,7,8]:
#     print("Yoz")
# else:
#     print("Kuz")

# 42-masala. Ikki sonni taqqoslash
# a = int(input("a = "))
# b = int(input("b = "))
# if a > b:
#     print("a katta")
# elif a < b:
#     print("b katta")
# else:
#     print("Teng")

# 43-masala. Parolni tekshirish (masalan, parol "12345")
# parol = input("Parolni kiriting: ")
# if parol == "12345":
#     print("To‘g‘ri parol")
# else:
#     print("Noto‘g‘ri parol")

# 44-masala. Katta yoki kichik harf
# harf = input("Bitta harf kiriting: ")
# if harf.isupper():
#     print("Katta harf")
# elif harf.islower():
#     print("Kichik harf")
# else:
#     print("Harf emas")

# 45-masala. Havo harorati darajasi
# t = float(input("Harorat: "))
# if t >= 35:
#     print("Juda issiq")
# elif t >= 20:
#     print("Iliq")
# elif t >= 0:
#     print("Sovuq")
# else:
#     print("Juda sovuq")

# 46-masala. O‘zbekistonlikmi?
# mamlakat = input("Mamlakatingiz: ")
# if mamlakat.lower() == "o'zbekiston" or mamlakat.lower() == "uzbekiston":
#     print("Siz O‘zbekistondasiz")
# else:
#     print("Boshqa mamlakat")

# 47-masala. Balandlik
# boy = int(input("Bo‘yingiz (sm): "))
# if boy < 160:
#     print("Qisqa")
# elif boy < 180:
#     print("O‘rtacha")
# else:
#     print("Baland")

# 48-masala. Kitob narxi
# narx = float(input("Kitob narxi: "))
# if narx < 20000:
#     print("Arzon")
# elif narx < 50000:
#     print("O‘rtacha")
# else:
#     print("Qimmat")

# 49-masala. Sport darajasi
# daraja = input("Sport darajangiz (yangi/o'rta/tajribali): ")
# if daraja == "yangi":
#     print("Yangi sportchi")
# elif daraja == "o'rta":
#     print("O‘rta darajali")
# else:
#     print("Tajribali sportchi")

# 50-masala. Sog‘liq holati (oddiy misol)
# isitma = input("Isitmangiz bormi? (ha/yo‘q): ")
# if isitma == "ha":
#     print("Shifokorga boring")
# else:
#     print("Sog‘ligingiz yaxshi")

# 51-masala. Kredit tasdiqlash
# kredit_ball = int(input("Kredit balingiz: "))
# if kredit_ball >= 700:
#     print("Kredit tasdiqlandi")
# else:
#     print("Kredit rad etildi")

# 52-masala. Kafedagi buyurtma
# buyurtma = input("Nima ichasiz: ")
# print(f"{buyurtma} tayyorlanmoqda...")

# 53-masala. Tezlik tekshiruvi
# tezlik = int(input("Tezlik: "))
# if tezlik > 80:
#     print("Tezlik oshirilgan!")
# else:
#     print("Tezlik normal")

# 54-masala. Ta’til turi
# oy = int(input("Oy raqami: "))
# if oy in [6,7,8]:
#     print("Yozgi ta’til")
# else:
#     print("Boshqa ta’til")

# 55-masala. Maktab bahosi
# baho = int(input("O‘rtacha baho: "))
# if baho >= 4.5:
#     print("Yuqori baho")
# elif baho >= 3.5:
#     print("O‘rtacha")
# else:
#     print("Past baho")

# 56-masala. Raqam yoki yo‘q
# qiymat = input("Biror narsa kiriting: ")
# if qiymat.isdigit():
#     print("Bu raqam")
# else:
#     print("Bu raqam emas")

