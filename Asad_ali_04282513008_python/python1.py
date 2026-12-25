# Hospitals={}

# def add_hospital():
#     while True:
#         hospital_id = int(input("Enter the id of the hospital ( must be whole numbers): "))
#         Hospitals[hospital_id] = {}
        


#         while True:
    
#             blood_groups =["A+","B+","AB+","O+","A-","B-","AB-","O-"]
#             blood_group =str(input("Enter the blood groups the hospital have: can be (A+, B+, AB+, O+, A-, B-, AB-, O-): ")).upper()
#             if blood_group in blood_groups:
#                 Hospitals[hospital_id][blood_group] = int(input("Enter the number of units of blood available (must be whole numbers): "))
#             else:
#                 print("Invalid blood group re-enter the correct blood group")
#             repeat=input("Do you want to add more blood groups? (y/n): ")
#             if repeat.lower().strip() == "n":
#                 break
#             else:
#                 continue

#         print("do you want to add another hospital? (y/n): ")
#         if input().lower().strip() == "n":
#             break
#         else:
#             continue
#     return Hospitals
# print(add_hospital())


# def count_up(n):
#     i = 0
#     while i < n:
#         yield i        # give one value, pause here
#         i += 1
 
# for x in count_up(3):  # prints 0, 1, 2, one at a time
#     print(x)


# def my_function():
#     print("First")
#     yield 10

#     print("Second")
#     yield 20

#     print("Third")
#     yield 30
# result = my_function()

# print(next(result))
# print(next(result))
# print(next(result))  

# def num():
# print(list(range(1, 1000)))
# def numbers():
#     for i in range(1, 1000001):
#         yield i
# for number in numbers():
#     print(number)

# def numbers():
#     return list(range(1, 1000001))
# print(numbers())

