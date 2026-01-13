#Simple countDown:
def countdown(n):
    if n==0:
       print("Lift off!")
    else:
        print(n)
        countdown(n-1)

countdown(5)   
#......................................
# factorial(0)=1
# factorial(n)=n*factorial(n-1)
print("............Factorial..................")
def factorial(n):
     if n==0:
          return 1
     else:
         return n * factorial(n-1)

print(factorial(5))    
print("...................................")   
#...............................................
print("......fibonacci....................")
# fib(0)=0
# fib(1)=1
# fib(n)=fib(n-1)+fib(n-2)

def fibonacci(n):
    if n<=1:
     return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)

for i in range(6):
    print(fibonacci(i),end="")
#.........................................

print("..........Reverse a string...........")
def rev(s):
    if len(s) == 0:
        return s
    else:
        return rev(s[1:]) +s[0]
    
print(rev("HELLO"))    
   
#...........................................
