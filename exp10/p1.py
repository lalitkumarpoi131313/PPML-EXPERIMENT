
class StringOperations:
    def __init__(self, text):
        self.text = text

    def to_upper(self):
        return self.text.upper()

class ChildStringOperations(StringOperations):
    def __init__(self, text):
        
        super().__init__(text)

    
    def show_upper(self):
        print("Uppercase String:", self.to_upper())


child_obj = ChildStringOperations("come to me")
child_obj.show_upper()