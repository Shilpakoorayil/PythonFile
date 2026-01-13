list1=["apple",1,3,4,5,"banana",True,6,7,8.3]
list2=[12,13,"orange"]

list5=[]
list4=list()
list6=list((1,2,3))
print("list6 :",list6)

print("list1[0] :",list1[0])
print("list1[-1] :",list1[-1])

print("list1[:4] :",list1[:4])
print("list1[2:] :",list1[2:])

print("list1[2.5] :",list1[2:5])
print("list1[::-1] :",list1[::-1])


print("list1+list2:",list1+list2)



#reassigning the variable
list1[1]="watermelon"
print("After reassignment:",list1)