tuple1=("apple",1,3,4.5,"banana",True,6,7,8.3)

#Tuple is read only, cannot reassign,immutable

tuple2=(12,13,"orange")

tuple3=() # Empty tuple
tuple4=tuple() # Empty tuple using tuple()
tuple5=tuple([1,2,3]) #Convert list to tuple
print("tuple5 :",tuple5)


print("tuple1[0] : ",tuple1[0])#First element
print("tuple1[0] : ",tuple1[-1])#Last element

print("tuple1[0] : ",tuple1[:4])#First 4 element
print("tuple1[0] : ",tuple1[2:])#First  index 2 till end

print("tuple1[0] : ",tuple1[2.5])#First index 2 to  4

print("tuple1[::-1] : ",tuple1[::-1])#Reverse tuple


#ConCatenation