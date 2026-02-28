ageStart=3
elementary=6
highSchool=6
college=4

futureAge=ageStart+elementary+highSchool+college

print(f"Your age after finishing a degree: {futureAge}")



item1 =float (input('Enter item 1 amount: '))
item2 =float (input('Enter item 2 amount: '))
item3 =float (input('Enter item 3 amount: '))

total=item1+item2+item3
totalAmount=total *.20

print(total)
print(f"Total Amount: {totalAmount}")

# def calculate_total_payment():
#     print("Welcome to Gaisano Total Payment Calculator 🛒")

    # Input prices of three items
    # item1 = float(input("Enter price of item 1: ₱"))
    # item2 = float(input("Enter price of item 2: ₱"))
    # item3 = float(input("Enter price of item 3: ₱"))
    #
    # # Calculate total before discount
    # total = item1 + item2 + item3
    #
    # # Apply 20% discount
    # discount = total * 0.20
    # final_payment = total - discount
    #
    # # Display results
    # print(f"\nOriginal Total: ₱{total:.2f}")
    # print(f"Discount (20%): ₱{discount:.2f}")
    # print(f"Total Payment after Discount: ₱{final_payment:.2f}")

# Run the program
#calculate_total_payment()

# height= float(input("Enter your height in meters: "))
# weight= float(input("Enter your weight in kilograms: "))
#
# bmi = weight / (height * height)
#
# print(f"Your BMI is: {bmi}

# age = int(input("Enter your age: "))
#
#
# if 0 <= age <= 12:
#     print("You are a child.")
# elif 13 <= age <= 19:
#     print("You are a teenager.")
# elif 20 <= age <= 59:
#     print("You are an adult.")
# elif age >= 60:
#     print("You are a senior.")
# else:
#     print("Invalid age entered.")

# dailyAllowance=1700
# dailySalary=1417.50
#
# weeklyAllowance=dailyAllowance*5
# weeklySalary=dailySalary*5
#
# monthlyAllowance=weeklyAllowance*4
# monthlySalary=weeklySalary*4
#
# TotalMonthlySalary= monthlySalary + monthlyAllowance
#
# print(f"Overall Monthly Salary: {TotalMonthlySalary}")

# me=1
# friends=5
# otherFriends=5
#
# seattoReserve=me+(friends*otherFriends)
#
# print(f'Seats to be reserved: {seattoReserve}')

# def triangle(n):
#     if n == 0:
#          return
#     else:
#          print('*' * n)
#          triangle(n - 1)
#
# triangle(5)
#
# def triangle(n, i=1):
#     if i > n:
#         return
#     else:
#         print('*' * i)
#         triangle(n, i + 1)
#
# triangle(5)
#
# def triangle(n, i=1):
#     if i > n:
#         return
#     else:
#         print(' ' * (n - i) + '*' * i)
#         triangle(n, i + 1)
#
# triangle(5)
#
# def triangle(n):
#     if n == 0:
#         return
#     else:
#         print(' ' * (5 - n) + '*' * n)
#         triangle(n - 1)
#
# triangle(5)
#
# def pyramid(n, i=1):
#     if i > n:
#         return
#     else:
#         print(' ' * (n - i) + '*' * (2 * i - 1))
#         pyramid(n, i + 1)
#
# pyramid(5)
#
# def to_binary(n):
#     if n == 0:
#         return ""
#     else:
#         return to_binary(n // 2) + str(n % 2)
#
# print(to_binary(13))  # Output: 1101

