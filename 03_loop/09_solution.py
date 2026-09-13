items = ["apple", "banana", "orange", "apple", "mangoo"]

unique_item = set()

for item in items:
    if item in unique_item:
        print("Duplicate: ", item)
        break

    unique_item.add(item)