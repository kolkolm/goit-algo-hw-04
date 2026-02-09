def get_cats_info(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            list_cats = file.readlines()
    except:
        print("File not found or corrupted")
        return []

    data = []

    for cat in list_cats:
        id_cat, name, age = cat.strip().split(",")
        data.append({"id": id_cat, "name": name, "age": age})

    return data

print(get_cats_info("exercise2/cats_file.txt"))