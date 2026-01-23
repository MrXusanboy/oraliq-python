# Darsdagi vazifa 
# 1
# for i in range(1, 5):
#     for j in range(1, 5):
#         if j == 1 or i == 1:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()


# 2
# for i in range(1, 5):
#     for j in range(1, 5):
#         if j == 1:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()

# 3
# for i in range(1, 5):
#     for j in range(1, 5):
#         if i == 1 or j == 1 or j == 4:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()

# 4
# for i in range(1, 5):
#     for j in range(1, 5):
#         if i == 1 or j == 1 or i == 4 or j == 4:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()

# 5
# for i in range(1, 6):
#     for j in range(1, 6):
#         if i == 1 or j == 1 or i == 5 or j == 5 or i == 3:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()

# 6
# for i in range(1, 6):
#     for j in range(1, 6):
#         if i == 1 or j == 1 or i == 5 or j == 5 or j == 3 or i == 3:
#             print("#", end=" ")
#         else:
#             print("0", end=" ")
#     print()


# 7
# for i in range(1, 6):
#     for j in range(1, 6):
#         if j == i:
#             print("0", end=" ")
#         else:
#             print("#", end=" ")
#     print()


# 8
# for i in range(1, 6):
#     for j in range(1, 6):
#         if j == 1 + i or j == 1 or i == 5 or i == j or j == 6 - i:
#             print("0", end=" ")
#         else:
#             print("#", end=" ")
#     print()

# 9
# for i in range(1, 6):
#     for j in range(1, 6):
#         if j == i or j == 6 - i:
#             print("0", end=" ")
#         else:
#             print("1", end=" ")
#     print()


# 10
# for i in range(1, 6):
#     for j in range(1, 6):
#         if j == i or j == 6-i or  j == 1 or j == 5 or i == 1 or i == 5:
#             print("0", end=" ")
#         else:
#             print("1", end=" ")
#     print()


#11
# row = int(input("row: "))
# col = int(input("col: "))
# ch = 65   

# for i in range(row):
#     for j in range(col):
#         print(chr(ch), end=" ")
#         ch += 1
#     print()



#12
# row = int(input('row: '))
# col = int(input('col: '))
# ch = 65 

# for i in range(row):
#     for j in range(col):
#         print(chr(ch), end=" ")
#     ch += 1
#     print()


# 13
# row = int(input("row: "))
# col = int(input("col: "))
# ch = 1

# for i in range(row):
#     for j in range(col):
#         print(ch, end=" ")
#         ch += 1
#     print()


# 14
# row = int(input("row: "))
# col = int(input("col: "))
# ch = 1

# for i in range(row):
#     for j in range(col):
#         print(ch, end=" ")
#         ch += 2
#     print()

# 15 
# row = int(input("row: "))
# col = int(input("col: "))
# num = 1

# for i in range(row):
#     first = num            
#     last = num + (col - 1) 

#     print(first, last)

#     num += col             


# 16

# row = int(input("row: "))
# col = int(input("col: "))
# num = 1

# for i in range(row):
#     first = num            
#     last = num + (col - 1) 
#     last = first + (row - 1)
#     print(first, last)

#     num += col             


