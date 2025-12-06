# Parent Class
class dad:

    def __init__(self, eyes, aggressive):
        self.eyes = eyes
        self.aggressive = aggressive

    def display(self): 
        print("The color of your eyes is", self.eyes)
        print("You are aggressive", self.aggressive)


# Child Class
class son(dad):

    def __init__(self, name, age, eyes, aggressive):
        self.name = name
        self.age = age
       
       # invoking the __init__ parent class
       # to access its attributes    
        super().__init__( eyes, aggressive)

# Object Creation
obj = son("Cole", 20, "brown", True)

# Calling the display method
obj.display()