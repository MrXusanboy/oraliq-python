# Task 1: List yaratish va elementlar bilan ishlash
# numbers = [10, 20, 30, 40, 50]
# numbers[0] = 100
# numbers.append(60)
# print(len(numbers))

# Task 2: Listdagi elementlarni qo'shish va tahrirlash
# fruits = ['apple', 'banana', 'cherry']
# fruits.append('orange')
# fruits.append('kiwi')
# fruits[1]='mango'
# fruits.sort()
# print(fruits)

# Task 3: Listning indekslari bilan ishlash
# students = ['Ali', 'Olim', 'Zarina', 'Jasur', 'Sabina']
# students.index('Zarina')
# print(students[0], students[-1])

# Task 4: Tuple yaratish va tahlil qilish
# my_tuple = (5, 10, 15, 20, 25)
# print(my_tuple[2])
# print(len(my_tuple))

# Task 5: Tuple va list orasidagi farqlar
# my_tuple = (1, 2, 3)
# my_list = [1, 2, 3]
# my_list.append(4)

# Task 6: List va tuple orasida konvertatsiya qilish
# colors = ('red', 'green', 'blue')
# color_list = list(colors)
# color_list.append('yellow')
# colors = tuple(color_list)
# print(colors)

# Task 7: Elementlarni qo'shish va teskari qilish
# numbers = [5, 10, 15, 20, 25]
# numbers.append(30)
# numbers.reverse()
# print(numbers)
# my_tuple = (10, 20, 30, 40)
# my_list = list(my_tuple)
# my_list.reverse()
# my_tuple = tuple(my_list)
# print(my_tuple)

# Task 8: List va tupledagi umumiy amal
# num_list = [10, 20, 30, 40]
# num_tuple = (50, 60, 70, 80)
# num_list += num_tuple
# print(min(num_list))
# print(max(num_list))

# Task 9: Tuple ichida tuple bilan ishlash
# nested_tuple = (1, 2, (3, 4, 5), 6, 7)
# print(nested_tuple[2])
# for i in nested_tuple:
# 	print(i)

# Task 10: Listdagi sonlarni ko'paytirish
# numbers = [2, 4, 6, 8, 10]
# new_numbers = []
# for i in numbers:
# 	new_numbers.append(i*2)
# print(new_numbers)

# Task 11: Listdan elementni olib tashlash
# my_list = ['apple', 'banana', 'cherry', 'date', 'fig']
# my_list.remove('cherry')
# del my_list[-1]
# print(my_list)

# Task 12: Listda elementlarni tartiblash
# ages = [34, 23, 45, 27, 56, 18]
# ages.sort()
# ages.reverse()
# print(ages)

# Task 13: Listdagi takroriy elementlarni olib tashlash
# numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]
# new_numbers = list(set(numbers))
# print(new_numbers)

# Task 14: Tuple'dagi eng katta va eng kichik qiymatlarni topish
# numbers = (10, 50, 25, 5, 100, 75)
# print(min(numbers))
# print(max(numbers))

# Task 15: List elementlarini juftliklarga bo'lish
# my_list = [10, 20, 30, 40, 50, 60]
# new_list = [tuple(my_list[0:2]), tuple(my_list[2:4]), tuple(my_list[4:6])]
# print(new_list)

# Task 16: Tuple'ni slicing (kesish) orqali ishlatish
# alphabet = ('a', 'b', 'c', 'd', 'e', 'f', 'g')
# alphabet = list(alphabet)
# alphabet1 = alphabet[0:3]
# alphabet2 = alphabet[4:7]
# new_alphaber = tuple(alphabet1)
# new_alphabet = tuple(alphabet2)
# print(new_alphaber)
# print(new_alphabet)

# Task 17: Listni for sikli orqali chiqarish
# names = ['Ali', 'Olim', 'Zarina', 'Jasur']
# for i in names:
# 	print(f'{i} - talaba')

# Task 18: Tuple'ni for sikli orqali chiqarish
# temperatures = (22, 25, 28, 30, 27, 23)
# print(temperatures)

# Task 19: Listdagi sonlarni topib yig'ish
# my_list = [1, 5, 'banana', 10, 'apple', 20]
# num=0
# for i in my_list:
# 	if isinstance(i, (int, float)):
# 		num+=i
# print(num)

# Task 20: Tuple va listda elementlarni almashtirish
# my_list = [10, 20, 30]
# my_tuple = (40, 50, 60)
# my_list[0] = my_tuple[0]
# print(my_list)

