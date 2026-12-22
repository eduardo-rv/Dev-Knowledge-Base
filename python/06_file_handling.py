# opening files - r(only reading), w(only writing), a(append add information), x, r+, w+
file = open('06_z1.txt', mode = 'r')      # opening file (direction, mode)
data = file.readline()                      # reading content
print(data)                                 # print content
file.close()                                # close file


# opening files - with
with open('06_z1.txt', mode = 'r') as file:
    data = file.readline()
    print(data)


# creating files
with open('06_z2.txt', mode = 'w') as file:     # crating new file called 06_z2.txt mode writing
    file.writelines(["This is a file created", "\nThis is another line to be added."])


# file handling
try:
    with open('file.txt', mode = 'r') as file:
        file.writelines(["\nThis is a new file created", "\nThis is another line to be added."])
except FileNotFoundError as e:
    print("error: ", e)
