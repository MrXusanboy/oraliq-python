# for soat in range(0,24):
#     for daqiqa in range(0,60):
#         for soniya in range(0,60):
#             print(f"{soat}:{daqiqa}:{soniya}")


# n = int(input("n: "))
# for i in range(1, n):
#     while i > 0:
#         q = i % 10
#         if q == 7:
#             print(i)
#             break
#         i //= 10


# n = int(input("n: "))
# sanoq = 0
# for i in range(2, n ):
#     check = True
#     for j in range(2, i // 2):
#         sanoq += 1 
#         if i % j == 0:
#             check = False
#             break
#         if check:
#             print(i)
# print(f"tub sonlar soni: {sanoq}  ")            


# row = int(input("row: "))
# col = int(input("col: "))
# for i in range(1, row+1):
#     for j in range(1,col+1):
#         if i == j or i +j == col + 1: 
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")    
    
#     print()

# row = int(input("row: "))
# col = int(input("col: "))
# for i in range(1, row):
#     for j in range(1,col):
#         if i == 1 or i == row or j == 1 or j == col: 
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# for i in range(1,6):
#     for j in range(1,6):
#         if j == 1:
#             print("*", end=" ")
#         else:
#             print("#", end=" ")
#     print()







# Darsdagi vazifa 

# for i in range(1, 5):
#     for j in range(1, 5):
#         if j == 1 or i == 1:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()



# for i in range(1, 5):
#     for j in range(1, 5):
#         if j == 1:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()


# for i in range(1, 5):
#     for j in range(1, 5):
#         if i == 1 or j == 1 or j == 4:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()

# for i in range(1, 5):
#     for j in range(1, 5):
#         if i == 1 or j == 1 or i == 4 or j == 4:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()


# for i in range(1, 6):
#     for j in range(1, 6):
#         if i == 1 or j == 1 or i == 5 or j == 5 or i == 3:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()


# for i in range(1, 6):
#     for j in range(1, 6):
#         if i == 1 or j == 1 or i == 5 or j == 5 or j == 3 or i == 3:
#             print("#", end=" ")
#         else:
#             print("0", end=" ")
#     print()



# for i in range(1, 6):
#     for j in range(1, 6):
#         if j == i:
#             print("0", end=" ")
#         else:
#             print("#", end=" ")
#     print()

# for i in range(1, 6):
#     for j in range(1, 6):
#         if j == 1 + i or j == 1 or i == 5 or i == j or j == 6 - i:
#             print("0", end=" ")
#         else:
#             print("#", end=" ")
#     print()


# for i in range(1, 6):
#     for j in range(1, 6):
#         if j == i or j == 6 - i:
#             print("0", end=" ")
#         else:
#             print("1", end=" ")
#     print()


