
class Parent:
    def show(self):
        """Display a message from the parent class."""
        print("This is the show() method from the Parent class.")


class Child(Parent):
    def show(self):
        """Override the parent's show() method."""
        print("This is the overridden show() method from the Child class.")

if __name__ == "__main__":
    
    parent_obj = Parent()
    parent_obj.show()  

   
    child_obj = Child()
    child_obj.show()   
 