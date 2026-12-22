# List [] - ordered, mutable, allow duplicate
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")     # add to end
fruits.insert(1, "mango")   # insert at specific index
fruits.pop()                # remove last item
print(fruits)


# Tuple () - ordered, immutable, allow duplicate
coordinates = (19.43, -99.13)
print(coordinates.count(19.43))     # how many times a value appears
print(coordinates.index(19.43))     # return idex position


# Set {} - unordered, mutable, no duplicates
set_a = {1, 2, 3, 4, 4, 4}      # automatically removes duplicates
set_b = {3, 4, 5, 6}
set_a.add(7)                    # add a value
set_a.discard(2)                # safe remove
print(set_a | set_b)            # all unique items
print(set_a & set_b)            # common items
print(set_a - set_b)            # only in a
print(set_a ^ set_b)            # in a or b but not both


# Dict {} - Key-Value pairs, mutable, keys uniques
menu_item = {"name": "expresso", "price": 1.99}
menu_item["size"] = "small"             # add new key-value pair
menu_item["price"] = 2.10               # update existing value

for key, value in menu_item.items():    # iterating over a dictionary
    print(f"{key}: {value}")
