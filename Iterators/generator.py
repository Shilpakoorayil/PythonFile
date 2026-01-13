#Simpler way to create iterator:

def numbers():
     yield 1
     yield 2
     yield 3

for n in numbers():
  print(n)
#...............................................................
 # yield pause the execution and return the value
 # when the function resumes it continoues from where it stopped
 #................................................................
print("........GENERATOR FOR COUNTING.....................")

def count(limit):
    i=1
    while i<= limit:
        yield i 
        i+=1

for n in count(5):
    print(n)     

#..................................................     
print(".Even.....")
def even_number(limit):
      for  i in range (0,limit+1,2):
        yield i
          
for n in even_number(10):
  print(n)
  #................................................

#   STUDY :
#   f: formatted string
