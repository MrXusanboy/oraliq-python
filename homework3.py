# # Boolean1
# A = int(input("A sonini kiriting: "))
# print("A musbatmi?", A > 0)

# # Boolean2
# A = int(input("A sonini kiriting: "))
# print("A toqmi?", A % 2 == 1)

# # Boolean3
# A = int(input("A sonini kiriting: "))
# print("A juftmi?", A % 2 == 0)

# # Boolean4
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# print("A > 2 va B <= 3 ?", A > 2 and B <= 3)

# # Boolean5
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# print("A = 0 yoki B < -2 ?", A == 0 or B < -2)

# # Boolean6
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# print("A <= B <= C ?", A <= B <= C)

# # Boolean7
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# print("B A va C orasidami?", (A < B < C) or (C < B < A))

# # Boolean8
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# print("A va B toq sonlarmi?", (A % 2 == 1) and (B % 2 == 1))

# # Boolean9
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# print("A yoki B dan kamida bittasi toqmi?", (A % 2 == 1) or (B % 2 == 1))

# # Boolean10
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# print("Faqat bittasi toqmi?", (A % 2 == 1) != (B % 2 == 1))

# # Boolean11
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# print("Ikkalasi ham toq yoki ikkalasi ham juftmi?", 
#       (A % 2 == 0 and B % 2 == 0) or (A % 2 == 1 and B % 2 == 1))

# # Boolean12
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# print("A, B, C sonlarning har biri musbatmi?", A > 0 and B > 0 and C > 0)

# # Boolean13
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# print("Hech bo‘lmaganda bittasi musbatmi?", A > 0 or B > 0 or C > 0)

# # Boolean14
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# print("Faqat bittasi musbatmi?", (A > 0) + (B > 0) + (C > 0) == 1)

# # Boolean15
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# print("Faqat ikkita son musbatmi?", (A > 0) + (B > 0) + (C > 0) == 2)

# # Boolean16
# n = int(input("Sonni kiriting: "))
# print("Son ikki xonali juft sonmi?", 10 <= n <= 99 and n % 2 == 0)

# # Boolean17
# n = int(input("Sonni kiriting: "))
# print("Son uch xonali toq sonmi?", 100 <= n <= 999 and n % 2 == 1)

# # Boolean18
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# print("Hech bo‘lmaganda 2 tasi tengmi?", A == B or A == C or B == C)

# # Boolean19
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# print("Hech bo‘lmaganda bir jufti qarama-qarshimi?", A == -B or A == -C or B == -C)

# # Boolean20
# n = int(input("Uch xonali son kiriting: "))
# a = n // 100
# b = (n // 10) % 10
# c = n % 10
# print("Barcha raqamlari har xilmi?", a != b and b != c and a != c)

# # Boolean21
# n = int(input("Uch xonali son kiriting: "))
# a = n // 100
# b = (n // 10) % 10
# c = n % 10
# print("Raqamlar ketma-ket o‘suvchi tartibdami?", a < b < c)

# # Boolean22
# n = int(input("Uch xonali son kiriting: "))
# a = n // 100
# b = (n // 10) % 10
# c = n % 10
# print("Raqamlar ketma-ket o‘suvchi yoki kamayuvchimi?", (a < b < c) or (a > b > c))

# # Boolean23
# n = int(input("Uch xonali son kiriting: "))
# a = n // 100
# b = (n // 10) % 10
# c = n % 10
# print("Sonni chapdan va o‘ngdan o‘qiganda bir xilmi?", a == c)

# # Boolean24
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# D = B * B - 4 * A * C
# print("Kvadrat tenglama haqiqiy ildizga egami?", D >= 0)

# # Boolean25
# x = float(input("x ni kiriting: "))
# y = float(input("y ni kiriting: "))
# print("Nuqta koordinata choragining 2-choragidami?", x < 0 and y > 0)

# # Boolean26
# x = float(input("x ni kiriting: "))
# y = float(input("y ni kiriting: "))
# print("Nuqta koordinata choragining 4-choragidami?", x > 0 and y < 0)

# # Boolean27
# x = float(input("x ni kiriting: "))
# y = float(input("y ni kiriting: "))
# print("Nuqta 2-chorak yoki 3-chorakdami?", (x < 0 and y > 0) or (x < 0 and y < 0))

# # Boolean28
# x = float(input("x ni kiriting: "))
# y = float(input("y ni kiriting: "))
# print("Nuqta 1-chorak yoki 3-chorakdami?", (x > 0 and y > 0) or (x < 0 and y < 0))

# # Boolean29
# x = float(input("x ni kiriting: "))
# y = float(input("y ni kiriting: "))
# x1 = float(input("x1 ni kiriting (chap yuqori): "))
# y1 = float(input("y1 ni kiriting (chap yuqori): "))
# x2 = float(input("x2 ni kiriting (o‘ng pastki): "))
# y2 = float(input("y2 ni kiriting (o‘ng pastki): "))
# print("Nuqta to‘rtburchak ichidami?", x1 < x < x2 and y2 < y < y1)

# # Boolean30
# a = int(input("a tomon: "))
# b = int(input("b tomon: "))
# c = int(input("c tomon: "))
# print("Uchburchak teng tomonlimi?", a == b == c)
 
#  # Boolean31
# a = int(input("a tomon: "))
# b = int(input("b tomon: "))
# c = int(input("c tomon: "))
# print("Uchburchak teng yonlimi?", a == b or a == c or b == c)

# # Boolean32
# a = int(input("a tomon: "))
# b = int(input("b tomon: "))
# c = int(input("c tomon: "))
# print("Uchburchak to‘g‘ri burchaklimi?", 
#       a*a + b*b == c*c or a*a + c*c == b*b or b*b + c*c == a*a)

# # Boolean33
# a = int(input("a tomon: "))
# b = int(input("b tomon: "))
# c = int(input("c tomon: "))
# print("Bu tomonlardan uchburchak yasash mumkinmi?", 
#       a + b > c and a + c > b and b + c > a)

# # Boolean34
# x = int(input("x koordinata (1–8): "))
# y = int(input("y koordinata (1–8): "))
# print("Berilgan (x, y) maydon oqmi?", (x + y) % 2 == 0)

# # Boolean35
# x1 = int(input("x1 ni kiriting: "))
# y1 = int(input("y1 ni kiriting: "))
# x2 = int(input("x2 ni kiriting: "))
# y2 = int(input("y2 ni kiriting: "))
# print("Ikkala maydon bir xil rangdami?", (x1 + y1) % 2 == (x2 + y2) % 2)

# # Boolean36
# x1 = int(input("x1 ni kiriting: "))
# y1 = int(input("y1 ni kiriting: "))
# x2 = int(input("x2 ni kiriting: "))
# y2 = int(input("y2 ni kiriting: "))
# print("Ruh (rook) bir yurishda o‘ta oladimi?", x1 == x2 or y1 == y2)

# # Boolean37
# x1 = int(input("x1 ni kiriting: "))
# y1 = int(input("y1 ni kiriting: "))
# x2 = int(input("x2 ni kiriting: "))
# y2 = int(input("y2 ni kiriting: "))
# print("Shoh (king) bir yurishda o‘ta oladimi?", 
#       abs(x1 - x2) <= 1 and abs(y1 - y2) <= 1)

# # Boolean38
# x1 = int(input("x1 ni kiriting: "))
# y1 = int(input("y1 ni kiriting: "))
# x2 = int(input("x2 ni kiriting: "))
# y2 = int(input("y2 ni kiriting: "))
# print("Fil (bishop) bir yurishda o‘ta oladimi?", abs(x1 - x2) == abs(y1 - y2))

# # Boolean39
# x1 = int(input("x1 ni kiriting: "))
# y1 = int(input("y1 ni kiriting: "))
# x2 = int(input("x2 ni kiriting: "))
# y2 = int(input("y2 ni kiriting: "))
# print("Farzin (queen) bir yurishda o‘ta oladimi?", 
#       x1 == x2 or y1 == y2 or abs(x1 - x2) == abs(y1 - y2))

# # Boolean40
# x1 = int(input("x1 ni kiriting: "))
# y1 = int(input("y1 ni kiriting: "))
# x2 = int(input("x2 ni kiriting: "))
# y2 = int(input("y2 ni kiriting: "))
# print("Ot (knight) bir yurishda o‘ta oladimi?", 
#       (abs(x1 - x2) == 1 and abs(y1 - y2) == 2) or 
#       (abs(x1 - x2) == 2 and abs(y1 - y2) == 1))

