# Functions
def calculate_tax(bill, tax_rate=0.15):
    return round(bill * tax_rate, 2)

print(f"Tax: {calculate_tax(100)}")         # default 0.15
print(f"Tax: {calculate_tax(100, 0.20)}")   # overrides default


# *args - accepts any number of positional arguments as a tuple
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total

print("Sum with *args:", sum_all(1, 2, 3, 4, 5))


# **kwargs - accepts any number of keyword argumentes as a diccionary
def sum_menu(**kwargs):
    total = 0
    for item, price in kwargs.items():
        print(f"Adding {item}: {price}")
        total += price
    return round(total, 2)

print("Total with **kwargs: ", sum_menu(coffee=2.50, cake=2.79, juice=3.00))


# Variable scope LEGB rule - local enclosing global built in
global_var = "I am global"

def outer_function():
    enclosing_var = "I am Enclosing"

    def inner_function():
        local_var = "I am Local"
        # Built-in example: print() and len() are available everywhere
        print(local_var)
        print(enclosing_var)
        print(global_var)

    inner_function()

outer_function()