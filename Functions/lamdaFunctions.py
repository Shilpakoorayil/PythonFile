#add two numbers:
def add(x,y):
    return x+y
sum=lambda x,y,z :x+y+z
mul=lambda x,y :x*y
square=lambda x:x**2


print(sum(5,10,60))
print(mul(5,10))
print(square(10))
#.....................................................................
#High order Function
#Calling another function argument
#......................................................................
def greet(name):
    return f"Helloo,{name}!"
def morning(name):
    return f"Good morning,{name}"
def welcome_message(func,user_name):
    message=func(user_name)
    print(message)

welcome_message(greet,"Shilpa")
welcome_message(morning,"Shilpa")
#.............................
print("......................................")
def chef(recipe):
    print("cooking in progress....!")
    dish=recipe()
    print("dish is ready")
    return dish

def make_pasta():
    return "pasta"

def make_pizza():
    return "pizza"

print(chef(make_pasta))
print(".............................")
print(chef(make_pizza))
#........................................................
print("................................")
def make_multipliier(n):
    def multiplier(x):
        return x*n
    return multiplier

text =make_multipliier(4)

print(text(5))
print(text(10))
#............................................................
print("....................Discount.............")
def create_discount(percent):
    def discount(price):
        return price-(price*percent/100)
    return discount

student_discount=create_discount(15)
normal_discount=create_discount(5)
employee_discount=create_discount(20)

print("Student dicount :",student_discount(500))

print("StudentNo2 dicount :",student_discount(300))
print("Employeet2 dicount :",employee_discount(800))
print("Normal dicount :",normal_discount(900))
print("................................................." )
#.........................................................