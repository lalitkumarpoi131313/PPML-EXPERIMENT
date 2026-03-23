
class Grandparent:
    def __init__(self, property_value):
        self.property_value = property_value

    def property(self):
        print("Grandparent Property:", self.property_value)


class Parent(Grandparent):
    def __init__(self, property_value, business_name):
        super().__init__(property_value)
        self.business_name = business_name

    def business(self):
        print("Parent Business:", self.business_name)


class Child(Parent):
    def __init__(self, property_value, business_name, education_level):
        super().__init__(property_value, business_name)
        self.education_level = education_level

    def education(self):
        print("Child Education:", self.education_level)



child_obj = Child("House & Land", "Family Store", "Master's Degree")


child_obj.property()   
child_obj.business()   
child_obj.education() 
