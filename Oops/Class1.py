class Product: 
 
 #Member function (method)
  def __init__(self,name,price,quantity):
     self.name=name
     self.price=price
     self.quantity=quantity
     print(f"{self.name} object created..")


   #Member function (method)
  def display_product(self):
     print(f"Product:{self.name}, Prize:{self.price}, Quantity : {self.quantity}")

  def total_value(self):
       return self.price*self.quantity
   
   #creating objects
product1= Product("Pen",10,5)
product2= Product("Notebook",50,3)
product3= Product("Pencil",5,13)

product1.display_product()
product2.display_product()

print(product1.name)
print(product1.quantity)
print(f"value",product1.total_value())

