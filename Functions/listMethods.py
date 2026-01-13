fruits=["apple","mang"]
fruits.append("cherry")
print("Append:",fruits)#add at the end

fruits.insert(1,"pineapple")
print("insert:",fruits)#insert according to the index given

fruits.extend(['grape',"orange"])
print("extend:",fruits)#add multiple values


fruits.remove("apple")
print("remove:",fruits)

fruits.pop()#by default remove last element
print("pop last :",fruits)

fruits.pop(0)#here removed based on index value
print("pop last :",fruits)

fruits.pop(1)
print("pop last :",fruits)

fruits.clear()#array must be empty
print("clear:",fruits)
#...................................
#index and count function use 
#sorting and reverse

#07/01/2026
#SERACHING AND COUNTING
fruits = ["apple", "banana", "cherry", "apple"]
# index(value) → returns index of first occurrence
print("index of 'banana':", fruits.index("banana"))
# count(value) → counts occurrences
print("count of 'apple':", fruits.count("apple"))
#////////////////////////////////////////////////////////
#Sorting & Reversing
nums = [3, 1, 4, 2]
# sort() → ascending order
nums.sort()
print("sorted ascending:", nums)
# sort(reverse=True) → descending order
nums.sort(reverse=True)
print("sorted descending:", nums)
# reverse() → reverse the list
nums.reverse()
print("reverse:", nums)
#.......................................................
print("....................................................")
print("Other Usefull Functions :")
nums = [1, 2, 3]
# len() → number of items
print("length:", len(nums))
# max() → maximum value
print("max:", max(nums))
# min() → minimum value
print("min:", min(nums))
# sum() → sum of elements
print("sum:", sum(nums))
# sorted(list) → returns new sorted list
print("sorted function:", sorted(nums, reverse=True))
slist=sorted(nums,reverse=True)
print(slist)
print(nums)
nums.sort(reverse=True)
print(nums)
print("..................................................")
#.............................................................
print("Copying :")
import copy #built in module
fruits = ["apple",["banana", "cherry"]]
# copy() → shallow copy
new_list = fruits.copy()
# new_list = copy.deepcopy(fruits)
fruits[1][0]="mango"
print("fryits:", fruits)
print("copy:", new_list)
print("----------------------------------------------------------")



