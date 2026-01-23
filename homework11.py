# total = 0
# while True:
#     n = int(input())
#     if n <= 0:
#         break
#     total += n
# print(total)

# a = int(input())
# b = int(input())
# s = 0
# for i in range(a, b+1):
#     s += i
# print(s)

# lst = []
# while True:
#     x = int(input())
#     if x == 0:
#         break
#     lst.append(x)
# print(lst)

# x = [1, 2, 3, 14, 5, 6, 6, 7]
# print(max(x))
# # yoki qo'lda
# mx = x[0]
# for i in x:
#     if i > mx:
#         mx = i
# print(mx)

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

# n = int(input())
# print(len(str(abs(n))))

# x = [1, 2, 0, 14, 5, -6]
# print(max(x), min(x))

# x = [-2, 31, 104, 51, 19, 7]
# i1 = x.index(max(x))
# i2 = x.index(min(x))
# x[i1], x[i2] = x[i2], x[i1]
# print(x)

# lst = [3, 7, 12, 5, 9]
# n = int(input())
# if n in lst:
#     print("Element bor")
# else:
#     print("Element yo’q")

# a = int(input())
# b = int(input())
# x, y = a, b
# while y != 0:
#     x, y = y, x % y
# print(x)

# a = int(input())
# b = int(input())
# x, y = a, b
# while y != 0:
#     x, y = y, x % y
# print(a * b // x)

# lst = [4, 8, 12, 3]
# n = int(input())
# print(n in lst)

# for n in range(100, 1000):
#     s = n//100 + n//10%10 + n%10
#     if 5 < s < 8:
#         print(n, end=' ')
# print()

# n = int(input())
# print(len(str(abs(n))))

# s = 0
# while True:
#     x = int(input())
#     if x == 0:
#         break
#     s += x
# print(s)

# mx = -10**9
# while True:
#     x = int(input())
#     if x == 0:
#         break
#     if x > mx:
#         mx = x
# print(mx)

# mn = 10**9
# while True:
#     x = int(input())
#     if x == 0:
#         break
#     if x < mn:
#         mn = x
# print(mn)

# lst = [3, 7, 1, 9]
# for x in lst:
#     print(x*2, end=' ')
# print()

# n = int(input())
# s = 0
# for i in range(1, n):
#     if n % i == 0:
#         s += i
# if s == n:
#     print("Mukammal son")
# else:
#     print("Mukammal son emas")

# n = int(input())
# temp = n
# while temp > 1:
#     if temp % 2 != 0:
#         print("darajasi emas")
#         break
#     temp //= 2
# else:
#     print("darajasi")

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

# n = int(input())
# f = 1
# for i in range(2, n+1):
#     f *= i
# print(f)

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

# n = int(input())
# for i in range(1, 11):
#     print(n, "x", i, "=", n*i)

# cars = ["Audi", "Tayota", "Mazda", "Volvo", "Lada"]
# mx = ""
# for s in cars:
#     if len(s) > len(mx):
#         mx = s
# print(mx)

# cars = ["Audi", "Tayota", "Mazda", "Volvo", "Lada"]
# for s in cars:
#     if s.lower().endswith('a'):
#         print(s)

# print(sum(range(1, 101)))

# juft = toq = 0
# for i in range(1, 51):
#     if i % 2 == 0:
#         juft += i
#     else:
#         toq += i
# print("juft yig'indisi =", juft)
# print("toq yig'indisi =", toq)

# cnt = 0
# for i in range(-80, 81):
#     if i % 7 == 0:
#         cnt += 1
# print(cnt)

# mevalar = ['olma', 'banan', 'apelsin', 'olma']
# print(mevalar.count('olma'))

# a = int(input())
# b = int(input())
# juft = toq = 0
# for i in range(a, b+1):
#     if i % 2 == 0:
#         juft += 1
#     else:
#         toq += 1
# print("juft:", juft, "toq:", toq)

# x = [1,2,3,4,5,6,6,7,8,9]
# cnt = 0
# for i in x:
#     if i % 2 == 0:
#         cnt += 1
# print(cnt)

# s = input()
# cnt = 0
# for c in s:
#     if c.isupper():
#         cnt += 1
# print(cnt)

# for i in range(1, 101):
#     if i % 15 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)

# dyumlar = [1, 2, 3, 4, 5]
# sm = [x * 2.54 for x in dyumlar]
# print(sm)

# sonlar = [5, 10, 15, 20, 25, 30]
# res = [x for x in sonlar if x % 2 == 0 and x > 10]
# print(res)

# sonlar = [5, 10, 15, 20, 25, 30]
# qoldiqlar = [x % 3 for x in sonlar]
# print(qoldiqlar)

# x = ["olma", "banana", "olcha", "limon", "olxo'ri"]
# for s in x:
#     if s.startswith('o'):
#         print(s)

# for i in range(1, 11):
#     if i % 2 == 1:
#         print(i)
#         break

# for i in range(1, 11):
#     if i % 2 == 0:
#         continue
#     print(i)

# while True:
#     s = input()
#     if s == "stop":
#         break
#     print("Siz kiritdingiz:", s)

# text = "salom dunyo"
# for c in text:
#     if c == 'a':
#         print("a topildi")
#         break

# s = 0
# while True:
#     n = int(input())
#     if n == 0:
#         break
#     if n < 0:
#         continue
#     s += n
# print(s)

# k = int(input())
# n = int(input())
# for i in range(n):
#     print(k)

# a = int(input())
# b = int(input())
# cnt = 0
# for i in range(a, b+1):
#     print(i)
#     cnt += 1
# print("soni:", cnt)

# a = int(input())
# b = int(input())
# cnt = 0
# for i in range(b-1, a, -1):
#     print(i)
#     cnt += 1
# print("soni:", cnt)

# narx = float(input())
# for kg in range(1, 11):
#     print(kg, "kg =", kg * narx)

# narx = float(input())
# for i in range(1, 11):
#     print(i/10, "kg =", i/10 * narx)

# narx = float(input())
# for i in range(12, 21, 2):
#     print(i/10, "kg =", i/10 * narx)

# a = int(input())
# b = int(input())
# s = 0
# for i in range(a, b+1):
#     s += i
# print(s)

# a = int(input())
# b = int(input())
# p = 1
# for i in range(a, b+1):
#     p *= i
# print(p)

# a = int(input())
# b = int(input())
# s = 0
# for i in range(a, b+1):
#     s += i*i
# print(s)

# n = int(input())
# s = 0.0
# for i in range(1, n+1):
#     s += 1/i
# print(s)

# n = int(input())
# s = 0
# for i in range(n, 2*n+1):
#     s += i*i
# print(s)

# n = int(input())
# p = 1.0
# for i in range(1, n+1):
#     p *= (1 + i/10)
# print(p)

# n = int(input())
# s = 0.0
# for i in range(1, n+1):
#     s += (-1)**(i+1) * (1 + i/10)
# print(s)

# n = int(input())
# s = 0
# for i in range(1, n+1):
#     s += 2*i - 1
#     print(i, "ning kvadrati =", s)

# a = float(input())
# n = int(input())
# p = 1
# for i in range(n):
#     p *= a
# print(p)

# a = float(input())
# n = int(input())
# p = 1
# for i in range(1, n+1):
#     p *= a
#     print(i, "-daraja =", p)

# a = float(input())
# n = int(input())
# s = 1
# p = 1
# for i in range(1, n+1):
#     p *= a
#     s += p
# print(s)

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

# a = int(input())
# b = int(input())
# cnt = 0
# while a >= b:
#     a -= b
#     cnt += 1
# print("bo'sh qism:", a)

# a = int(input())
# b = int(input())
# cnt = 0
# while a >= b:
#     a -= b
#     cnt += 1
# print(cnt)

# n = int(input())
# k = int(input())
# qoldiq = n
# butun = 0
# while qoldiq >= k:
#     qoldiq -= k
#     butun += 1
# print("butun:", butun, "qoldiq:", qoldiq)

# n = int(input())
# while n > 1 and n % 3 == 0:
#     n //= 3
# if n == 1:
#     print("3 - ning darajasi")
# else:
#     print("3 - ning darajasi emas")

# n = int(input())
# k = 0
# while n > 1:
#     n //= 2
#     k += 1
# print(k)

# n = int(input())
# res = 1
# while n > 0:
#     res *= n
#     n -= 2
# print(res)

# n = int(input())
# k = 1
# while k*k <= n:
#     k += 1
# print(k)

# n = int(input())
# k = 0
# while (k+1)*(k+1) <= n:
#     k += 1
# print(k)

# n = int(input())
# k = 0
# p = 1
# while p <= n:
#     p *= 3
#     k += 1
# print(k)

# n = int(input())
# k = 0
# p = 1
# while p*3 <= n:
#     p *= 3
#     k += 1
# print(k)

