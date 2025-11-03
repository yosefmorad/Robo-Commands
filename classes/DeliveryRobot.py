from classes.robot import Robot
class DeliveryRobot(Robot):


    def __init__(self ,name  ,location:list):
        super().__init__(name)
        self.location = location

    def where(self):
        return self.location