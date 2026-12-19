# Basic data types
name = "Eduardo"    # str - string
age = 23            # int - integer
price = 19.99       # float - decimal number
is_active = True    # bool - boolean


#  Check the type of any variable
print(type(name), type(age), type(price), type(is_active))


# Strings
greeting = "Hello World"
print(len(greeting))    # Length of the string
print(greeting[0])      # First character
print(greeting[-1])     # Last character
print(greeting[0:5])    # Slicing


# Implicit conversion: int + float = float
total = 10 + 2.5    # 12.5 float


# Explicit conversion: int(), float(), str()
user_age_str = "30"
user_age_str = int(user_age_str)
print(user_age_str + 5)


# NOTE: input() always return a strign
# num = int(input("Enter a number: "))
