student={"name" :"Ravi","age":20,"grade":"A"}

print(student["name"])#Ravi
student["age"]=21
student["course"]="cs"
print(student)



student2 = {
    "name" :"John",
    "age" : 20,
    "course":"cs"
}
print(student2["name"])#John
print(student2.get("age"))#20
print(student2.keys())
print(student2.values())