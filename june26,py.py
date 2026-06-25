# 1. You have a list containing mixed data types represented as strings. Write a Python program 
# using a filter() and lambda function to keep only the alphabetic items letters only and 
# remove any numeric strings from the list." 
    # items = ['sql', '123', 'python'] 
    # result = filter(lambda x: x.isalpha(), items)
    # print(list(result))

    # # 2. You are managing an e-commerce inventory database. Given a list of product dictionaries, 
    # # write a Python program using a filter() and lambda function to extract and display only the 
    # # products that are currently in stock (instock: True) 

    # products= [ {'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True}
    # , {'id': 2, 'name': 'smartphone', 
    # 'category': 'electronics', 'price': 800, 'instock': False} ]


    # in_stock_products = list(filter(lambda product: product['instock'] == True, products))
    # print(in_stock_products)

# 3. Create a simple calculator program using Python functions.  
# Create four separate functions: add(), subtract(), multiply(), and divide() Each function 
# should take two numbers as parameters and return the result Create a main calculator() 
# function that: 
#  Displays a menu with options (Add, Subtract, Multiply, Divide, Exit) 
#  Takes user input to select an operation  
#  Gets two numbers from the user  
#  Calls the appropriate function based on user choice  
#  Displays the result 
#  Continues until the user chooses to exit the program
# def add(a, b):
#     return a + b

# def subtract(a, b):
#     return a - b

# def multiply(a, b):
#     return a * b

# def divide(a, b):
#     if b == 0:
#         return 'Cannot divide by zero'
#     return a / b

# def calculator():
#     while True:
#         print('\nCalculator Menu')
#         print('1. Add')
#         print('2. Subtract')
#         print('3. Multiply')
#         print('4. Divide')
#         print('5. Exit')

#         choice = input('Enter your choice: ')

#         if choice == '5':
#             print('Exiting Calculator...')
#             break

#         if choice in ['1', '2', '3', '4']:
#             num1 = float(input('Enter first number: '))
#             num2 = float(input('Enter second number: '))

#             if choice == '1':
#                 result = add(num1, num2)
#             elif choice == '2':
#                 result = subtract(num1, num2)
#             elif choice == '3':
#                 result = multiply(num1, num2)
#             elif choice == '4':
#                 result = divide(num1, num2)

#             print('Result =', result)

#         else:
#             print('Invalid choice. Please try again.')

# calculator()


# 4. Create a function, remove_at_idx, with the following features:  
#  Takes a list as its first argument.  
#  Takes a positive index as its second argument.  
#  Removes the element at the given index and decreases the index of all subsequent 
# elements by one 
#  Returns a new list with the element removed.
# def remove_at_idx(lst, idx):
#     new_list = []

#     for i in range(len(lst)):
#         if i != idx:
#             new_list.append(lst[i])

#     return new_list


# # Example
# numbers = [10, 20, 30, 40, 50]

# result = remove_at_idx(numbers, 2)

# print('Original List:', numbers)
# print('New List:', result)


# # 5. Define a function which can generate a list where the values are square of numbers between 
# # 1 and 20 (both included). Then the function needs to print the first 5 elements in the list. 
# def print_squares():
#     squares = [x**2 for x in range(1, 21)]
#     print(squares[:5])

# print_squares()


# 6. Given a list of course dictionaries, write a Python program using a lambda function to filter 
# and display only those courses that belong to the 'history' genre. course = [ {'title': 'Ancient 
# Civilizations', 'genre': 'history'}, {'title': 'Corporate Finance', 'genre': 'commerce'}, {'title': 
# 'Modern World History', 'genre': 'history'} ] 

# course = [
#     {'title': 'Ancient Civilizations', 'genre': 'history'},
#     {'title': 'Corporate Finance', 'genre': 'commerce'},
#     {'title': 'Modern World History', 'genre': 'history'}
# ]

# history_courses = list(filter(lambda x: x['genre'] == 'history', course))

# for c in history_courses:
#     print(c)

# 7. You have a list of blacklisted domains. Write a Python program using a lambda function to 
# filter a list of emails and return only the ones that are considered spam those that match any 
# domain in the blacklist.  
# emails = ['ram.sharma@gmail.com', 'spam@hooya.com', 'virus@malware.net', 
# ‘shyam.kumar@workcorp.com’] 
# blacklist = ('@hooya.com', '@malware.net') 

# emails = [
#     'ram.sharma@gmail.com',
#     'spam@hooya.com',
#     'virus@malware.net',
#     'shyam.kumar@workcorp.com'
# ]

# blacklist = ('@hooya.com', '@malware.net')

# spam_emails = list(filter(lambda email: email.endswith(blacklist), emails))

# print('Spam Emails:')
# for email in spam_emails:
#     print(email)


# 8. Applying a 20% discount to all items in a shopping cart: price = [100, 50, 200, 75] implement 
# using lambda function
# price = [100, 50, 200, 75]
# discounted_prices= list(map(lambda x: x - 0.2 * x, price))
# print(discounted_prices)
