#..............ITERATOR AND GENERATOR IN PYTHON .........................

# numbers = [10,20,30]

# it =iter(numbers)

# print(next(it))
# print(next(it))
# print(next(it))
#..........................................................................................
print("Creating ourown iterator class:")
#Creating ourown iterator class:
class count:
    def __init__(self,limit):
        self.limit=limit
        self.current=1


    def __iter__(self):
        return self
    

    def __next__(self):
        if self.current <= self.limit:
            value =self.current
            self.current +=1
            return value
        else:
            raise StopIteration
        
c= count(5)
for i in c:
     print(i)      
     
    
 #..............................................................
 


            



