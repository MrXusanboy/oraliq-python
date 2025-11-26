# Foydalanuvchidan raqam so'rang va u 0 dan katta bo'lsa, uni yig'indiga qo'shib boring. 0 kiritilganda, yig'indini chiqarin.
# total = 0
# while True:
#     n = int(input())
#     if n <= 0:
#         break
#     total += n
# print(total)

# A dan B gacha bo’lgan sonlarni yig’indisni ekranga chiqaring.
# a = int(input())
# b = int(input())
# s = 0
# for i in range(a, b+1):
#     s += i
# print(s)

# Foydalanuvchi ekrandan bir nechta raqamlarni ketma – ket kiritadi va kiritlgan raqamlarni list ga qo’shing va hosil bo’lgan listni ekranga chiqaring.
# lst = []
# while True:
#     x = int(input())
#     if x == 0:
#         break
#     lst.append(x)
# print(lst)

# x = [1, 2, 3, 14, 5, 6, 6, 7] berilgan list ning katta elemantini toping
# x = [1, 2, 3, 14, 5, 6, 6, 7]
# print(max(x))
# # yoki qo'lda
# mx = x[0]
# for i in x:
#     if i > mx:
#         mx = i
# print(mx)

# x = [1, 2, 3, 14, 5, 6, 6, 7] berilgan list ning katta elemanti nechanchi index da ekanligni chiqaring
# x = [1, 2, 3, 14, 5, 6, 6, 7]
# print(x.index(max(x)))
# # yoki qo'lda
# mx = x[0]
# idx = 0
# for i in range(len(x)):
#     if x[i] > mx:
#         mx = x[i]
#         idx = i
# print(idx)

# Ekrandan kirtilgan biror sonning necha xonali ekanligni aniqlang
# n = int(input())
# print(len(str(abs(n))))

# x = [1, 2, 0, 14, 5, -6] berilgan list ning katta elemanti va kichik elementini toping
# x = [1, 2, 0, 14, 5, -6]
# print(max(x), min(x))

# x = [-2, 31, 104, 51, 19, 7] berilgan list ning katta elemantini va kichik elementlarni o’rnini almashting va hosil borga listni ekranga chiqaring
# x = [-2, 31, 104, 51, 19, 7]
# i1 = x.index(max(x))
# i2 = x.index(min(x))
# x[i1], x[i2] = x[i2], x[i1]
# print(x)

# List yaratiladi va ekrandan son kiritiladi kiritilgan son listning ichida bor bo’lsa “Element bor” aks holda “Element yo’q” kabi so’zlarni chiqaring
# lst = [3, 7, 12, 5, 9]
# n = int(input())
# if n in lst:
#     print("Element bor")
# else:
#     print("Element yo’q")

# While operatoridan foydalanib berilgan A va B sonlaring EKUB ni chiqaring
# a = int(input())
# b = int(input())
# x, y = a, b
# while y != 0:
#     x, y = y, x % y
# print(x)

# While operatoridan foydalanib berilgan A va B sonlaring EKUK ni chiqaring
# a = int(input())
# b = int(input())
# x, y = a, b
# while y != 0:
#     x, y = y, x % y
# print(a * b // x)

# List berilgan listning ichida biz qidirgan element bor yoki yoqligni tekshirirng bor bo'lsa True aks holda False chiqaring
# lst = [4, 8, 12, 3]
# n = int(input())
# print(n in lst)

# Barcha 3 - xonali sonlar ichida raqamlari yi'gindisi 5 dan katta va 8 dan kichik bo'lganlarini ekranga chiqaring
# for n in range(100, 1000):
#     s = n//100 + n//10%10 + n%10
#     if 5 < s < 8:
#         print(n, end=' ')
# print()

# Ekrandan son kiritilsa shu son kecha xonali ekangini aniqlang
# n = int(input())
# print(len(str(abs(n))))

# Ekrandan sonlar kiritiladi masalalan 5 yoki 10 ta shun sonlarni yig'indisini chiqaring
# s = 0
# while True:
#     x = int(input())
#     if x == 0:
#         break
#     s += x
# print(s)

# Ekrandan sonlar kiritiladi masalalan 5 yoki 10 ta shun sonlarni kattasini chiqaring
# mx = -10**9
# while True:
#     x = int(input())
#     if x == 0:
#         break
#     if x > mx:
#         mx = x
# print(mx)

# Ekrandan sonlar kiritiladi masalalan 5 yoki 10 ta shun sonlarni kichigini chiqaring
# mn = 10**9
# while True:
#     x = int(input())
#     if x == 0:
#         break
#     if x < mn:
#         mn = x
# print(mn)

# List yarating hosil bolgan listning har bir elementiga 2 ni ko'paytirib ekranga chiqaring
# lst = [3, 7, 1, 9]
# for x in lst:
#     print(x*2, end=' ')
# print()

# Mukammal son yoki Mukammal son elasligini tekshiring
# n = int(input())
# s = 0
# for i in range(1, n):
#     if n % i == 0:
#         s += i
# if s == n:
#     print("Mukammal son")
# else:
#     print("Mukammal son emas")

# Ekrandan son kiritilsa shu son 2 ning darajasi bo'lsa darajasi aks holda darajasi emas kabi so'zlarni chiqaring
# n = int(input())
# temp = n
# while temp > 1:
#     if temp % 2 != 0:
#         print("darajasi emas")
#         break
#     temp //= 2
# else:
#     print("darajasi")

# Ekrandan son kiritilsa shu son 2 ning darajasi bo'lsa nechanchi darajasi ekanligini aks holda darajasi emas kabi so'zlarni chiqaring
# n = int(input())
# k = 0
# temp = n
# while temp > 1:
#     if temp % 2 != 0:
#         print("darajasi emas")
#         break
#     temp //= 2
#     k += 1
# else:
#     print(k, "- darajasi")

# Ekrandan son kiritiladi shu sonning faktorialini chiqaring
# n = int(input())
# f = 1
# for i in range(2, n+1):
#     f *= i
# print(f)

# List berilgan x = [1,23,10,45,-41,56,78,13] shu listning juft va toq elementlarini 2 ta alohida listga yuklang
# x = [1,23,10,45,-41,56,78,13]
# juft = []
# toq = []
# for i in x:
#     if i % 2 == 0:
#         juft.append(i)
#     else:
#         toq.append(i)
# print("juft =", juft)
# print("toq =", toq)

# Ekrandan biror son kiritilsa shunga mos holda karra jadvalini chiqaring
# n = int(input())
# for i in range(1, 11):
#     print(n, "x", i, "=", n*i)

# List berilgan cars = ["Audi", "Tayota", "Mazda", "Volvo", "Lada"] berilgan list elementlari ichidan eng uzun so'zni toping va uni ekranga chiqaring
# cars = ["Audi", "Tayota", "Mazda", "Volvo", "Lada"]
# mx = ""
# for s in cars:
#     if len(s) > len(mx):
#         mx = s
# print(mx)

# List berilgan cars = ["Audi", "Tayota", "Mazda", "Volvo", "Lada"] berilgan list elementlari ichidan a harfi bilan tugaydiganlarni ekranga chiqaring
# cars = ["Audi", "Tayota", "Mazda", "Volvo", "Lada"]
# for s in cars:
#     if s.lower().endswith('a'):
#         print(s)

# 1 dan 100 gacha bo’ldan sonlarni yig’indisini toping
# print(sum(range(1, 101)))

# 1 da 50 gacha bo’lgan toq va juft sonlarni yig’indisini hisoblash.
# juft = toq = 0
# for i in range(1, 51):
#     if i % 2 == 0:
#         juft += i
#     else:
#         toq += i
# print("juft yig'indisi =", juft)
# print("toq yig'indisi =", toq)

# -80 dan 80 gacha bo’lgan sonlar ichida 7 ga bo’linadiganlarni nechta ekanligini toping.
# cnt = 0
# for i in range(-80, 81):
#     if i % 7 == 0:
#         cnt += 1
# print(cnt)

# List berilgan mevalar = ['olma', 'banan', 'apelsin', 'olma'] Listning ichida nechta ‘olma’ so’z borligni aniqlang.
# mevalar = ['olma', 'banan', 'apelsin', 'olma']
# print(mevalar.count('olma'))

# A dan B gacha sonlar berilgan berilgan son ichida nechta toq va juft sonlar borligni aniqlang.
# a = int(input())
# b = int(input())
# juft = toq = 0
# for i in range(a, b+1):
#     if i % 2 == 0:
#         juft += 1
#     else:
#         toq += 1
# print("juft:", juft, "toq:", toq)

# List x = [1,2,3,4,5,6,6,7,8,9] berilgan list ichida 2 ga bo’linadiganlarni nechta ekanligini aniqlang.
# x = [1,2,3,4,5,6,6,7,8,9]
# cnt = 0
# for i in x:
#     if i % 2 == 0:
#         cnt += 1
# print(cnt)

# Ekrandan matn kiritiladi masalan: “Welcome to System” shu matn ichida nechta katta harf bor ekanligini aniqlang.
# s = input()
# cnt = 0
# for c in s:
#     if c.isupper():
#         cnt += 1
# print(cnt)

# 1 dan 100 gacha raqamlarni chop eting, lekin: Agar raqam 3 ga bo'linadigan bo'lsa "Fizz", 5 ga "Buzz", 3 va 5 ga "FizzBuzz"
# for i in range(1, 101):
#     if i % 15 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)

# Berilgan ro'yxatdagi har bir o'lchovni dyuymdan santimetrga o'zgartiring (1 dyuym = 2.54 sm).
# dyumlar = [1, 2, 3, 4, 5]
# sm = [x * 2.54 for x in dyumlar]
# print(sm)

# sonlar = [5, 10, 15, 20, 25, 30]. Berilgan ro'yxatdagi faqat juft va 10 dan katta sonlarni olish.
# sonlar = [5, 10, 15, 20, 25, 30]
# res = [x for x in sonlar if x % 2 == 0 and x > 10]
# print(res)

# sonlar = [5, 10, 15, 20, 25, 30] berilgan ro’yxatning har bir elementini 3 ga bo’lgandagi qoldiqni yangi ro’yxatga yuklang
# sonlar = [5, 10, 15, 20, 25, 30]
# qoldiqlar = [x % 3 for x in sonlar]
# print(qoldiqlar)

# Ro’yxat berilga x = ["olma", "banana", "olcha", "limon", "olxo'ri"] Berilgan ro’yxat ichida ‘o’ harfidan boshlangan barcha elemetlarni chiqaring
# x = ["olma", "banana", "olcha", "limon", "olxo'ri"]
# for s in x:
#     if s.startswith('o'):
#         print(s)

# 1 dan 10 gacha bo'lgan sonlarni tekshirib, birinchi uchragan toq sonni topganimizda tsiklni to'xtatamiz.
# for i in range(1, 11):
#     if i % 2 == 1:
#         print(i)
#         break

# 1 dan 10 gacha bo'lgan sonlarni tekshirib, faqat toq sonlarni chiqaramiz (juft sonlarni o'tkazib yuboramiz).
# for i in range(1, 11):
#     if i % 2 == 0:
#         continue
#     print(i)

# Foydalanuvchi ‘stop’ so`zini kiritguncha qadar tsikl davom etadigan dastur tuzing
# while True:
#     s = input()
#     if s == "stop":
#         break
#     print("Siz kiritdingiz:", s)

# Berilgan matnda birinchi uchragan 'a' harfini topganda tsiklni to'xtatamiz.
# text = "salom dunyo"
# for c in text:
#     if c == 'a':
#         print("a topildi")
#         break

# Sonlar yig'indisini topish (continue bilan). Foydalanuvchi kiritgan manfiy sonlarni o'tkazib, ijobiy sonlar yig'indisini topamiz
# s = 0
# while True:
#     n = int(input())
#     if n == 0:
#         break
#     if n < 0:
#         continue
#     s += n
# print(s)

# For1. k va n butun sonlar berilgan (n > 0). k sonini n marta chigaruvchi programma tuzilsin.
# k = int(input())
# n = int(input())
# for i in range(n):
#     print(k)

# For2. a va b butun sonlari berilgan (a < b). a va b sonlar orasidagi barcha butun sonlami (a va b ni ham) chiqaruvchi va chiqarilgan sonlar sonini chiqaruvchi programma tuzilsin.
# a = int(input())
# b = int(input())
# cnt = 0
# for i in range(a, b+1):
#     print(i)
#     cnt += 1
# print("soni:", cnt)

# For3. a va b butun sonlan berilgan (a < b). a va b sonlari orasidagi barcha butun sonlami (a va b dan tashqari) kamayish tartibida chiqaruvchi va chiqarilgan sonlar sonini chiqaruvchi progma tuzilsin.
# a = int(input())
# b = int(input())
# cnt = 0
# for i in range(b-1, a, -1):
#     print(i)
#     cnt += 1
# print("soni:", cnt)

# For4. Bir kg konfetning narxi berilgan (hagiqiy son). 1, 2, .... 10 kg konfetni narxini chigaruvchi programma tuzilsin.
# narx = float(input())
# for kg in range(1, 11):
#     print(kg, "kg =", kg * narx)

# For5. Bir kg konfetning narxi berilgan (haqiqiy son). 0.1, 0.2, ..., 0.9, 1 kg konfetni narxini chiqaruvchi programma tuzilsin.
# narx = float(input())
# for i in range(1, 11):
#     print(i/10, "kg =", i/10 * narx)

# For6. Bir kg konfetning narxi berilgan (haqiqiy son). 1.2, 1.4, ... 2 kg konfetni narxini chiqaruvchi programma tuzilsin.
# narx = float(input())
# for i in range(12, 21, 2):
#     print(i/10, "kg =", i/10 * narx)

# For7. a va b butun sonlari berilgan (a < b). a dan b gacha bo'lgan barcha butun sonlar yig'indisini chiqaruvchi programma tuzilsin.
# a = int(input())
# b = int(input())
# s = 0
# for i in range(a, b+1):
#     s += i
# print(s)

# For8. a va b butun sonlari berilgan (a < b). a dan b gacha bo'lgan barcha butun sonlar ko'paytmasini chiqaruvchi programma tuzilsin.
# a = int(input())
# b = int(input())
# p = 1
# for i in range(a, b+1):
#     p *= i
# print(p)

# For9. a va b butun sonlari berilgan (a < b). a dan b gacha bo'lgan barcha butun sonlar kvadratlarining yig'indisini chiqaruvchi programma tuzilsin.
# a = int(input())
# b = int(input())
# s = 0
# for i in range(a, b+1):
#     s += i*i
# print(s)

# For10. n butun soni berilgan (n > 0). S=1+1/2+1/3+…+1/n
# n = int(input())
# s = 0.0
# for i in range(1, n+1):
#     s += 1/i
# print(s)

# For11. n butun soni berilgan (n > 0). S= n² +(n+1)²+(n+2)²+... (2*n)²
# n = int(input())
# s = 0
# for i in range(n, 2*n+1):
#     s += i*i
# print(s)

# For12. n butun soni berilgan (n > 0) S=1.1*1.2*1.3*... 
# n = int(input())
# p = 1.0
# for i in range(1, n+1):
#     p *= (1 + i/10)
# print(p)

# For13. n butun soni berilgan (n > 0) S= 1.1 - 1.2 + 1.3 -...
# n = int(input())
# s = 0.0
# for i in range(1, n+1):
#     s += (-1)**(i+1) * (1 + i/10)
# print(s)

# For14. n butun soni berilgan (n > 0) n^2 = 1 + 3 + 5 +...+(2*n-1)
# n = int(input())
# s = 0
# for i in range(1, n+1):
#     s += 2*i - 1
#     print(i, "ning kvadrati =", s)

# For15. n butun soni va a haqiqiy soni berilgan (n > 0) a ning n-darajasi
# a = float(input())
# n = int(input())
# p = 1
# for i in range(n):
#     p *= a
# print(p)

# For16. n butun soni va a haqiqiy soni berilgan (n > 0) 1 dan n gacha darajalarni chiqarish
# a = float(input())
# n = int(input())
# p = 1
# for i in range(1, n+1):
#     p *= a
#     print(i, "-daraja =", p)

# For17. 1 + a + a² + ... + a^n
# a = float(input())
# n = int(input())
# s = 1
# p = 1
# for i in range(1, n+1):
#     p *= a
#     s += p
# print(s)

# For18. 1 - a + a² - a³ + ... + (-1)^n * a^n
# a = float(input())
# n = int(input())
# s = 1
# p = 1
# for i in range(1, n+1):
#     p *= -a
#     s += p
# print(s)

# For19. n! chiqarish
# n = int(input())
# f = 1
# for i in range(1, n+1):
#     f *= i
# print(f)

# For20. 1! + 2! + ... + n!
# n = int(input())
# s = 0
# f = 1
# for i in range(1, n+1):
#     f *= i
#     s += f
# print(s)

# While1. A > B, A kesmada nechta B joylashadi (faqat ayirish)
# a = int(input())
# b = int(input())
# cnt = 0
# while a >= b:
#     a -= b
#     cnt += 1
# print("bo'sh qism:", a)

# While2. A > B, nechta B joylashadi
# a = int(input())
# b = int(input())
# cnt = 0
# while a >= b:
#     a -= b
#     cnt += 1
# print(cnt)

# While3. N ni K ga bo'lish (faqat + va -)
# n = int(input())
# k = int(input())
# qoldiq = n
# butun = 0
# while qoldiq >= k:
#     qoldiq -= k
#     butun += 1
# print("butun:", butun, "qoldiq:", qoldiq)

# While4. n 3 ning darajasimi
# n = int(input())
# while n > 1 and n % 3 == 0:
#     n //= 3
# if n == 1:
#     print("3 - ning darajasi")
# else:
#     print("3 - ning darajasi emas")

# While5. n = 2^k bo'lsa k ni topish
# n = int(input())
# k = 0
# while n > 1:
#     n //= 2
#     k += 1
# print(k)

# While6. Ikki karra faktorial n!!
# n = int(input())
# res = 1
# while n > 0:
#     res *= n
#     n -= 2
# print(res)

# While7. k² > n eng kichik k
# n = int(input())
# k = 1
# while k*k <= n:
#     k += 1
# print(k)

# While8. k² <= n eng katta k
# n = int(input())
# k = 0
# while (k+1)*(k+1) <= n:
#     k += 1
# print(k)

# While9. 3^k > n eng kichik k
# n = int(input())
# k = 0
# p = 1
# while p <= n:
#     p *= 3
#     k += 1
# print(k)

# While10. 3^k <= n eng katta k
# n = int(input())
# k = 0
# p = 1
# while p*3 <= n:
#     p *= 3
#     k += 1
# print(k)

