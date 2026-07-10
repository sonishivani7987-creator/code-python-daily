# A class named Shape is given to you as a part of the prefix code. Write a class named Square that is derived from Shape with the following specification:
# Attributes
# Only those attributes that are specific to the derived class are mentioned below. The rest have to be inherited from the base class.
# side: int, side of the square
# Methods
# Only those methods that are specific to the derived class are mentioned below. The rest have to be inherited from the base class.
# (1) __init__: accept side as an argument:
# (2) Call the constructor of the base class and set the name attribute to "Square" using it.
# (3) Assign side to the corresponding attribute of this class.
# (4) Call the methods compute_area and compute_perimeter within the constructor.
# (5) compute_area: compute the area of the square and assign it to the attribute area.
# (6) compute_perimeter: compute the perimeter of the square and assign it to the attribute perimeter.


# class ke andar jo function hote h use methods kehte h 



class Shape:
    def __init__(self, name):
        self.name = name
        self.area = None
        self.perimeter = None

    def display(self):
        print(f'{self.name} has an area of {self.area} and perimeter of {self.perimeter}')



class Square(Shape):

    def __init__(self, side):
        super().__init__("Square")   # Shape ka constructor call   # keep in mind 
        self.side = side             # square ki side
        
        # self.compute_area()          # area calculate
        # self.compute_perimeter()     # perimeter calculate

    def compute_area(self):
        self.area = self.side * self.side

    def compute_perimeter(self):
        self.perimeter = 4 * self.side