
class Father:
    def skill(self):
        print("Father's Skill: Farming")


class Mother(Father):
    def skill2(self):
        print("Mother's Skill: Cooking")


class Child(Mother):
    def skill3(self):
        print("Child's Skill: Studying")

child_obj = Child()

child_obj.skill()    
child_obj.skill2()   
child_obj.skill3()
