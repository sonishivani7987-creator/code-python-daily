# create a class laptop with attributes : brand , RAM , price . create  2 object 
# with different value 


class laptop:
    brand = " default"    # class attribute shared by all the object
    RAM = " defoult 8GB"
    price = "defoult 1 lakh "

laptop1 = laptop()    
laptop1.brand = "macbook"
laptop1.RAM ="16GB"
print(laptop.brand)
print(laptop1.brand)



laptop2 = laptop()
laptop2.brand = "Lenovo"
print(laptop2.brand)
