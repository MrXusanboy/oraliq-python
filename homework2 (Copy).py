# save_password = 1111
# balance = 560000
# urinish = 0
# tizim_ochiq = False

# while urinish < 3:
#     input_pass = int(input("Parol kiriting: "))
#     if input_pass == save_password:
#         tizim_ochiq = True
#         break
#     else:
#         print("Parol xato")
#         urinish = urinish + 1

# if tizim_ochiq:
#     print("1. Balansni tekshirish")
#     print("2. Naqd pul olish")
#     print("3. SMS xabar ulash")
#     print("4. Parolni o'zgartirish")
#     print("5. Mobil aloqa uchun to'lov")
#     print("6. Kredit to'lovlari")
#     print("7. Komunal to'lovlar")
#     print("8. Dasturdan chiqish")

#     tanlov = int(input("Tanlang: "))

#     if tanlov == 1:
#         print("Sizning balansingiz:", balance)

#     elif tanlov == 2:
#         print("1. 50 ming")
#         print("2. 100 ming")
#         print("3. 150 ming")
#         print("4. 200 ming")
#         print("5. 300 ming")
#         print("6. 400 ming")
#         print("7. Boshqa summa")
#         print("8. Orqaga")
        
#         summa_tanlov = int(input("Summani tanlang: "))
#         yechish = 0

#         if summa_tanlov == 1:
#             yechish = 50000
#         elif summa_tanlov == 2:
#             yechish = 100000
#         elif summa_tanlov == 3:
#             yechish = 150000
#         elif summa_tanlov == 4:
#             yechish = 200000
#         elif summa_tanlov == 5:
#             yechish = 300000
#         elif summa_tanlov == 6:
#             yechish = 400000
#         elif summa_tanlov == 7:
#             yechish = int(input("Summani kiriting: "))
        
#         if summa_tanlov != 8:
#             if balance >= yechish:
#                 balance = balance - yechish
#                 print("Pul yechildi. Qoldiq:", balance)
#             else:
#                 print("Mablag' yetarli emas")

#     elif tanlov == 3:
#         print("1. SMS xabarni o'chirish")
#         print("2. SMS xabarni yoqtirish")
#         print("3. Orqaga")
#         sms_tanlov = int(input("Tanlang: "))
#         if sms_tanlov == 1:
#             print("SMS xizmati o'chirildi")
#         elif sms_tanlov == 2:
#             print("SMS xizmati yoqildi")

#     elif tanlov == 4:
#         yangi_parol = int(input("Yangi parolni kiriting: "))
#         save_password = yangi_parol
#         print("Parol o'zgartirildi")

#     elif tanlov == 5:
#         print("1. Uzmobile")
#         print("2. Beeline")
#         print("3. Ucell")
#         print("4. UMS")
#         print("5. Perfectum")
#         print("6. Orqaga")
#         mobil_tanlov = int(input("Tanlang: "))
        
#         if mobil_tanlov != 6:
#             raqam = input("Raqamni kiriting: ")
#             tolov = int(input("Summani kiriting: "))
#             if balance >= tolov:
#                 balance = balance - tolov
#                 print("To'lov bajarildi. Qoldiq:", balance)
#             else:
#                 print("Mablag' yetarli emas")

#     elif tanlov == 6:
#         kredit_id = input("Kredit raqamini kiriting: ")
#         tolov = int(input("Summani kiriting: "))
#         if balance >= tolov:
#             balance = balance - tolov
#             print("Kredit to'landi. Qoldiq:", balance)
#         else:
#             print("Mablag' yetarli emas")

#     elif tanlov == 7:
#         print("1. Elektr energiyasi")
#         print("2. Jarimalar")
#         print("3. Gaz")
#         print("4. Suv")
#         print("5. Orqaga")
#         komunal_tanlov = int(input("Tanlang: "))
        
#         if komunal_tanlov != 5:
#             hisob = input("Hisob raqamni kiriting: ")
#             tolov = int(input("Summani kiriting: "))
#             if balance >= tolov:
#                 balance = balance - tolov
#                 print("To'lov qabul qilindi. Qoldiq:", balance)
#             else:
#                 print("Mablag' yetarli emas")
                
#     elif tanlov == 8:
#         print("Xayr, salomat bo'ling")

# else:
#     print("Karta bloklandi")

