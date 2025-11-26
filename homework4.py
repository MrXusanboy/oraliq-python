# 1. Berilgan ikki sonning yig'indisini aniqlovchi dastur tuzing.
# a = int(input("a: "))
# b = int(input("b: "))
# print("Natija:", a + b)

# 2. Berilgan ikki sonning ko'paytmasini aniqlovchi dastur tuzing.
# a = int(input("a: "))
# b = int(input("b: "))
# print("Natija:", a * b)

# 3. Berilgan sonni 7ga bo'lgandagi qoldig'ini toping.
# a = int(input("son: "))
# print("Qoldiq:", a % 7)

# 4. Berilgan ikki xonali sonni teskarisiga chiqaruvchi dastur tuzing.
# a = int(input("2 xonali son: "))
# bir = a % 10
# on = a // 10
# print(bir * 10 + on)

# 5. Berilgan A uzunlikdagi kesmanida B uzunlikdagi kesmadan necha marta joylashtirsa bo'ladi.
# a = int(input("a: "))
# b = int(input("b: "))
# print("Natija:", a // b)

# 6. Kiritilgan ismga salom beradigan dastur tuzing. (input: Hasan output: Salom Hasan)
# ism = input("ism: ")
# print("Salom", ism)

# 7. Berilgan so'zga boshidan ham oxiridan ham 'a' belgisini qo'shib qo'yadigan dastur tuzing.(input: Sarvar output: aSarvara)
# soz = input("so'z: ")
# print('a' + soz + 'a')

# 8. Berilgan so'zga teskarisini aytadigan dastur tuzing.
# soz = input("so'z: ")
# print(soz[::-1])

# 9. A ta bino bor har bitta binoda Btadan qavat bor har qavatda Cta xona bor har bitta xonada Dta parta bor. Umumiy nechta parta bor.
# a = int(input("bino: "))
# b = int(input("qavat: "))
# c = int(input("xona: "))
# d = int(input("parta: "))
# print("Jami:", a * b * c * d)

# 10. Berilgan sonning kvadratini aniqlovchi dastur tuzing.
# a = int(input("son: "))
# print("Kvadrati:", a * a)

# 11. Kvadratning tomoni berilgan uning perimetri va yuzasini aniqlovchi dastur tuzing. P = 4*a S = a*a
# a = int(input("tomon: "))
# print("P:", 4 * a)
# print("S:", a * a)

# 12. Aylananing radiusi berilgan uning diametri yuzasi va uzunligini topuvchi dastur tuzing. D=2*R S = pi*R*R L= 2*pi*R
# r = int(input("radius: "))
# pi = 3.14
# print("D:", 2 * r)
# print("S:", pi * r * r)
# print("L:", 2 * pi * r)

# 13. Berilgan gradusni necha radianga teng ekanligini aniqlovchi dastur tuzing.
# g = float(input("gradus: "))
# pi = 3.14
# print("Radian:", g * (pi / 180))

# 14. Berilgan L metrni santimetr, millimetr, kilometrdagi qiymatlarini aniqlovchi dastur tuzing.
# m = float(input("metr: "))
# print("sm:", m * 100)
# print("mm:", m * 1000)
# print("km:", m / 1000)

# 15. Berilgan uch xonali sonning raqamlarini bittaga kamaytirib ekranga chiqaruvchi dastur tuzing. Input 312 output 201
# a = int(input("3 xonali son: "))
# yuz = a // 100
# on = (a // 10) % 10
# bir = a % 10
# yangi = (yuz - 1) * 100 + (on - 1) * 10 + (bir - 1)
# print("Natija:", yangi)

# 16. 2 ta son berilgan. Boshqa o'zgaruvchi ochmagan holda ularning qiymatini almashtiruvchi dastur va algoritm tuzing.
# a = int(input("a: "))
# b = int(input("b: "))
# a, b = b, a
# print("a:", a, "b:", b)

# 17. 3 ta son berilgan. Boshqa o'zgaruvchi ochmagan holda ularning qiymatini almashtiruvchi dastur va algoritm tuzing.
# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# a, b, c = b, c, a
# print(a, b, c)

# 18. Sonlar o'qida 3ta nuqta A, B va C nuqtalari berilgan AB, AC va BC kesmalarning uzunliklarini aniqlovchi dastur tuzing.
# a = int(input("A: "))
# b = int(input("B: "))
# c = int(input("C: "))
# print("ab:", abs(a - b))
# print("ac:", abs(a - c))
# print("bc:", abs(b - c))

