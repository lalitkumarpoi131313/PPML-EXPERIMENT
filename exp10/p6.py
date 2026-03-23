
class MyNumber:
    def __init__(self, value):
        
        if not isinstance(value, (int, float)):
            raise TypeError("Value must be an integer or float")
        self.value = value

    def __add__(self, other):
        
        if not isinstance(other, MyNumber):
            return NotImplemented  
        
        return MyNumber(self.value + other.value)





