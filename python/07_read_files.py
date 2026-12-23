# read() - prints all
with open('07_z1.txt', mode = 'r') as file:
    print(file.read())


# read(n) - prints n values
with open('07_z1.txt', 'r') as file:
    print(file.read(4))


# readline() - prints the first line
with open('07_z1.txt', 'r') as file:
    print(file.readline())


# readlines() - prints a list of all lines
with open('07_z1.txt', mode = 'r') as file:
    print(file.readlines())


# readlines() with for
with open('07_z1.txt', mode = 'r') as file:
    data = file.readlines()
    
    for item in data:
        print(item)
