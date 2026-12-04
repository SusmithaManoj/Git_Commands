library = {
    1: {
        "ID": 1,
        "name": "Susmitha",
        "age": 25
    },

    2: {
        "ID": 2,
        "name": "Manoj",
        "age": 27
    },

    3: {
        "ID": 3,
        "name": "Thashu",
        "age": 2
    }
}
for key, value in library.items():
    print("ID:", value.get("ID"))
    print("Name:", value.get("name"))
    print("Age:", value.get("age"))
    print("----------------")
library.update({
    4: {
        "ID": 4,
        "name": "Krishu",
        "age": 1
    }
})
print("After Updating:",library)
library.clear()
print(library)