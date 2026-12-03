#..................................tasks...........................
# # 1. Square of a number
# try:
#     num = float(input("Enter a number: "))
#     print("Square is:", num ** 2)
# except ValueError:
#     print("Error: Please enter a valid number.")
# # 2. Division with error handling
# try:
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
#     result = num1 / num2
#     print("Result:", result)
# except ValueError:
#     print("Error: Invalid input! Please enter numbers only.")
# except ZeroDivisionError:
#     print("Error: Cannot divide by zero.")

# # 3. List index handling
# numbers = [10, 20, 30, 40, 50]

# try:
#     index = int(input("Enter index (0-4): "))
#     print("Value:", numbers[index])
# except ValueError:
#     print("Error: Please enter a valid integer index.")
# except IndexError:
#     print("Error: Index out of range.")

# # 4. Different messages for different errors
# try:
#     a = float(input("Enter first value: "))
#     b = float(input("Enter second value: "))
#     print("Division:", a / b)
# except ValueError:
#     print("Error: Invalid number input.")
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")
# # 5. File handling
# try:
#     with open("data.txt", "r") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("Error: File 'data.txt' not found.")

# # 6. Strong password validation
# password = input("Enter password: ")

# try:
#     if len(password) < 8:
#         raise ValueError("Password must be at least 8 characters long.")
    
#     if not any(c.isupper() for c in password):
#         raise ValueError("Password must contain an uppercase letter.")
    
#     if not any(c.islower() for c in password):
#         raise ValueError("Password must contain a lowercase letter.")
    
#     if not any(c in "@#$%&*" for c in password):
#         raise ValueError("Password must contain a special character (@#$%&*).")
    
#     print("Password is strong!")

# except ValueError as e:
#     print("Error:", e)
# # 7. Simple password length check
# password = input("Enter password: ")

# try:
#     if len(password) < 8:
#         raise ValueError("Password must be at least 8 characters long.")
#     print("Password accepted!")
# except ValueError as e:
#     print("Error:", e)
# # 8. File processing (division)
# try:
#     with open("numbers.txt", "r") as infile, open("results.txt", "w") as outfile:
#         for line in infile:
#             try:
#                 a, b = map(float, line.strip().split(","))
#                 result = a / b
#                 outfile.write(f"{result}\n")
#             except ValueError:
#                 outfile.write("Error: Invalid data\n")
#             except ZeroDivisionError:
#                 outfile.write("Error: Division by zero\n")

#     print("Results saved in results.txt")

# except FileNotFoundError:
#     print("Error: numbers.txt file not found.")
# #.................................question no 9............................
# def banking_system():
#     balance = 0.0

#     while True:
#         print("\n--- Banking System ---")
#         print("1. Deposit")
#         print("2. Withdraw")
#         print("3. Check Balance")
#         print("4. Exit")

#         choice = input("Enter your choice: ")

#         try:
#             if choice == '1':
#                 amount = float(input("Enter amount to deposit: "))
                
#                 if amount < 0:
#                     print("Error: Cannot deposit negative amount.")
#                 else:
#                     balance += amount
#                     print("Deposited successfully!")

#             elif choice == '2':
#                 amount = float(input("Enter amount to withdraw: "))
                
#                 if amount < 0:
#                     print("Error: Cannot withdraw negative amount.")
#                 elif amount > balance:
#                     print("Error: Insufficient balance.")
#                 else:
#                     balance -= amount
#                     print("Withdrawal successful!")

#             elif choice == '3':
#                 print("Current balance:", balance)

#             elif choice == '4':
#                 print("Thank you for using the banking system.")
#                 break

#             else:
#                 print("Error: Invalid choice.")

#         except ValueError:
#             print("Error: Please enter a valid number.")
# banking_system()
