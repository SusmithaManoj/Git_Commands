student={
    "student1":{"name":"manoj","age":30,"course":"tally","Level":1
},"student2":{"name":"susmi","age":25,"course":"AWS","Level":4
},"student3":{"name":"thashu","age":3,"course":"spoken-english","Level":1
}}
print(student.values())
print(student["student1"]["name"])
for student,detials in student.items():
    print(student)
    for key,value in detials.items():
        print("FOR LOOP",key,":",value)

# print(student.keys())
# print(student.values())
# print(student.get("name"))
# print(student.items())
# student.update({"age":28})
# print(student)
# print(student.pop("Level"))
# student.popitem()
# print(student)
# student.clear()
# print(student)