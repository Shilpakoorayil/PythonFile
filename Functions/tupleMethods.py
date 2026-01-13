print("Demonstration")
# Tuple example
fruits = ("apple", "banana", "cherry", "apple")
# count()
apple_count = fruits.count("apple")
print("Count of apple:", apple_count)
# index()
banana_index = fruits.index("banana")
print("Index of banana:", banana_index)
print(".....................................................")

nums = (5, 2, 8, 3, 2)
# Length
print("Length:", len(nums))
# Maximum & Minimum
print("Max:", max(nums))
print("Min:", min(nums))
# Sum of elements
print("Sum:", sum(nums))
# Membership test
print("Is 3 in tuple?", 3 in nums)
# Concatenation
new_nums = nums + (10, 20)
print("Concatenated tuple:", new_nums)
# Repetition
print("Repeated tuple:", nums * 2)
print(",..,.........................................")
#..............................................................
print("Original dictionary")
student = {"name": "Anu", "age": 20, "grade": "A"}
print("Original dictionary:", student)
# keys(), values(), items()
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
print("..................................................")
#................................................................

# get()
# student['name']
print("Get name:", student.get("name"))
print("Get roll with default:", student.get("roll",101))
# update()
student.update({"age":21, "city":"Kochi"})
print("After update:", student)
print("...................................")
#................................................................
# pop() and popitem()
print("pop() and popitem()")
removed_grade = student.pop("grade")
print("Removed grade:", removed_grade)
removed_item = student.popitem()
print("Removed last item:", removed_item)
print("After popitem:", student)
print(".................................")
#.................................................
# setdefault()
print(student)
print(student.setdefault("grade","B"))
# student.setdefault("grade","B")
print("After setdefault:", student)
# student.setdefault("grade","A")
print(student.setdefault("grade","A"))
print("After setdefault:", student)
# copy() and clear()
student_copy = student.copy()
print("Copy:", student_copy)
student.clear()
print("After clear:", student)
#.............COPY AND CLEAR.........................................
print(".............................")
student_copy = student.copy()
print("Copy:", student_copy)
student.clear()
print("After clear:", student)
#................................................