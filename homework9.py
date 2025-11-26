# Stringlarni qo‘shish (concatenation): Foydalanuvchi ismi va familiyasini alohida kiritadi. Ushbu ismlar stringlar sifatida saqlansin va birlashtirilgan to‘liq ismni ekranga chiqaring.
# ism = input("ism: ")
# familiya = input("familiya: ")
# print(ism + " " + familiya)

# f-stringni qo‘llash: Foydalanuvchi ismi va yoshi kiritiladi. f-strings yordamida matnni shunday chiqaring: "Sizning ismingiz [ism], yoshingiz [yosh].”
# ism = input("ism: ")
# yosh = input("yosh: ")
# print(f"Sizning ismingiz {ism}, yoshingiz {yosh}.")

# upper(), lower(), title(), capitalize() amallarini qo‘llash: Foydalanuvchi biror matn kiritadi. Shu matnni quyidagicha ekranga chiqaring: katta harflarda, kichik harflarda, sarlavha usulida (title), birinchi harfini katta qilib.
# soz = input("so'z: ")
# print(soz.upper())
# print(soz.lower())
# print(soz.title())
# print(soz.capitalize())

# trip(), rstrip(), lstrip() amallarini qo‘llash: Foydalanuvchi bo‘shliqlar bilan boshlangan va tugagan biror matn kiritadi. Shu matndan barcha bo‘shliqlarni olib tashlang, faqat o‘ng yoki faqat chap tomondagi bo‘shliqlarni olib tashlab natijani ekranga chiqaring.
# soz = input("so'z: ")
# print(soz.strip())
# print(soz.rstrip())
# print(soz.lstrip())

# Inputdan olingan qiymatlar bilan stringlar: Foydalanuvchidan ismingiz, yoshingiz va sevimli rangingizni so'rang. Olingan ma'lumotlar bilan quyidagi formatda matn chiqaring: "Salom, [ism]. Siz [yosh] yoshdasiz va sizning sevimli rangingiz [rang].”
# ism = input("ism: ")
# yosh = input("yosh: ")
# rang = input("rang: ")
# print(f"Salom, {ism}. Siz {yosh} yoshdasiz va sizning sevimli rangingiz {rang}.")

# Bir nechta amallarni birlashtirish: Foydalanuvchidan ismni kichik harflarda kiritishni so‘rang. Keyin ushbu ismni katta harflarda chiqaring va keyin to‘liq formatlangan holda (faqat birinchi harfini katta) qayta yozing.
# ism = input("ism: ")
# print(ism.upper())
# print(ism.capitalize())

# Oddiy arifmetik amallar: Foydalanuvchidan ikkita son kiritishni so'rang. Ushbu sonlar ustida qo'shish, ayirish, ko'paytirish, bo'lish va darajaga ko'tarish amallarini bajaring va natijalarni ekranga chiqaring.
# a = int(input("a: "))
# b = int(input("b: "))
# print("qoshish:", a + b)
# print("ayirish:", a - b)
# print("kopaytirish:", a * b)
# print("bolish:", a / b)
# print("daraja:", a ** b)

# Float bilan amallar: Foydalanuvchidan ikkita haqiqiy (float) son kiritishni so'rang. Ular ustida bo'lish va darajaga ko'tarish amallarini bajaring, natijalarni ekranga chiqaring.
# a = float(input("a: "))
# b = float(input("b: "))
# print("bolish:", a / b)
# print("daraja:", a ** b)

# Type() metodi: Foydalanuvchidan biror ma'lumot kiritishni so'rang. Bu kiritilgan qiymatning turini type() yordamida aniqlang va ekranga chiqaring.
# narsa = input("bir narsa yozing: ")
# print(type(narsa))

# Type casting (cating): Foydalanuvchidan ikkita son kiritishni so'rang. Ularni avval stringga o'girib qo'shing, keyin integerga o'girib qo'shing va natijalarni solishtiring.
# a = input("a: ")
# b = input("b: ")
# print("string:", a + b)
# print("integer:", int(a) + int(b))

# Bool bilan shartlarni tekshirish: Foydalanuvchidan son kiritishni so'rang va shu son 10 dan katta yoki kichikligini tekshirib, natijani True yoki False sifatida ekranga chiqaring.
# son = int(input("son: "))
# print(son > 10)

# Arifmetik amallar va type casting: Foydalanuvchidan ikkita son kiritib, ularni qo'shing, lekin avval sonlardan birini floatga o‘giring va keyin natijani integer yoki float qiymat sifatida chiqaring.
# a = int(input("a: "))
# b = int(input("b: "))
# b = float(b)
# print("Natija:", a + b)

# Mantiqiy operatsiyalar: Foydalanuvchidan son kiritib, shu sonning juft yoki toq ekanligini tekshiring va natijani True yoki False sifatida chiqaring.
# son = int(input("son: "))
# print(son % 2 == 0)

# Perimetr va yuzani hisoblash: Foydalanuvchidan to‘rtburchakning uzunligi va eni kiritilishini so‘rang. To‘rtburchakning perimetrini va yuzasini hisoblang.
# a = int(input("uzunlik: "))
# b = int(input("eni: "))
# print("P:", 2 * (a + b))
# print("S:", a * b)

# Aylananing uzunligi va yuzasi: Foydalanuvchidan aylananing radiusini float shaklda kiritishni so‘rang. Aylananing uzunligi va yuzasini hisoblang (π = 3.14 deb oling).
# r = float(input("radius: "))
# pi = 3.14
# print("L:", 2 * pi * r)
# print("S:", pi * r * r)

# Narxlarni solishtirish: Foydalanuvchidan ikkita mahsulotning narxini float shaklda kiritishni so‘rang. Qaysi mahsulot arzon ekanligini aniqlang.
# n1 = float(input("narx 1: "))
# n2 = float(input("narx 2: "))
# print(n1 < n2)

# O‘rtacha qiymatni hisoblash: Foydalanuvchidan uchta son kiritishni so‘rang va ularning o‘rtacha qiymatini hisoblang.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# print("o'rtacha:", (a + b + c) / 3)

# Sonning kvadrat ildizini topish: Foydalanuvchidan musbat son kiritishni so‘rang. Ushbu sonning kvadrat ildizini hisoblang (float turida).
# son = float(input("son: "))
# print("Ildiz:", son ** 0.5)

