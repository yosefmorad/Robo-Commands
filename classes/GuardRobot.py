from classes.robot import Robot
class GuardRobot(Robot):


    def MovableMixin(self):
        return "I can't move"

    def where(self):
        return "I can't move always in the same place"


