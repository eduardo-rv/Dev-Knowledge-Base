# Exception handling
def divide_by(a, b):
    return a/b

try:
    ans = divide_by(40, 0)
except ZeroDivisionError as e:          # when you know the error
    print(e, "we cannot divide by zero")
except Exception as e:                  # returns the name error
    print("Something went wrong!", e)   # prints name error
    print(e.__class__)                  # prints class error
