# Conditional statements if, elif, else
bill_total = 120
discount = 10

if bill_total > 100 and bill_total < 200:
    print("Bill is over 100")
    bill_total -= discount
elif bill_total >= 200:
    print("Bill is 200 or more")
    bill_total -= 25
else:
    print("No discount applied")

print(f"Final bill: {bill_total}")


# Match statements
http_status = 404

match http_status:
    case 200 | 201:
        print("Success")
    case 400:
        print("Bad Request")
    case 404:
        print("Not Found")
    case 500 | 501:
        print("Server Error")
    case _: # Default case (else)
        print("Unknown Status")


# For loop - use when you known how many times to iterate
favorites = ["Expresso", "Cake", "Sandwich"]

for idx, item in enumerate(favorites):
    print(f"{idx}: {item}")


# While loop
count = 0

while count < len(favorites):
    print(f"{favorites[count]}")    #print item 0 , 1, 2
    count += 1

# Loop Control - break, continue, pass
for item in favorites:
    if item == "Cake":
        continue    # skips the rest of this iterarions and moves to the next item
    if item == "Sandwich":
        break       # stops the loop completely
    print(item)


# pass is a placeholder that does nothing - prevents empty block systax errors
for i in range(3):
    pass
