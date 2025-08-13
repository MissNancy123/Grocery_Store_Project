ItemAvailableDict = {}
ShoppingDict = {}

# Welcome User
userName = input("Please enter your name: ")
WelcomeMessage = f"Welcome to my store {userName}"
lenWCMsg = len(WelcomeMessage)
print("*" * lenWCMsg)
print(WelcomeMessage)
print("*" * lenWCMsg)

# Read data from text file
with open("available_grocery_items.txt", "r") as my_file:
    file_line = my_file.readline()  # skip heading if present
    ItemAvailable = my_file.readlines()

# Fetch items from list and add to a dictionary
print("*********** Items Available in Our Store ***********")
for item in ItemAvailable:
    item_name = item.split()[0]
    item_price = item.split()[1]
    print(f"{item_name} : {item_price}")
    ItemAvailableDict[item_name] = float(item_price)
print("*" * 20)

# Prompt user to add items
proceedShopping = input("Do you wish to proceed (yes/no): ")

while proceedShopping.lower() == "yes":
    item_added = input("Add an item: ").title()
    if item_added in ItemAvailableDict:
        item_quantity = int(input("Enter quantity: "))
        ShoppingDict[item_added] = {
            "quantity": item_quantity,
            "Subtotal": ItemAvailableDict[item_added] * item_quantity
        }
        print(ShoppingDict)
    else:
        print("Unable to add unavailable item")
    
    # Always ask again
    proceedShopping = input("Do you wish to add more items (yes/no): ")

# Bill summary
print("\n**** Bill Summary ****\n")
print(f"{'Item':<12}{'Quantity':<12}{'Subtotal':<12}")
total = 0
for key in ShoppingDict:
    qty = ShoppingDict[key]['quantity']
    sub = ShoppingDict[key]['Subtotal']
    print(f"{key:<12}{qty:<12}{sub:<12}")
    total += sub

print("-" * 36)
print(f"{'Total Amount:':<24}{total:<12}")
print("*********** Thank You ***********")
print("Hope to see you back soon!")
