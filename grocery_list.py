print("🛒 Welcome to Grocery List Generator")
print("Type your grocery items.")
print("Type 'done' when you are finished.\n")

grocery_list = []

while True:
    item = input("Add item: ")
    if item == "":
        continue
    if item.lower() == "done":
        break

    grocery_list.append(item)
    

print("\n🧾 Your Grocery List:")
for index, item in enumerate(grocery_list, start=1):
  print("-", item)

print("\nTotal items:", len(grocery_list))