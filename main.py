from classes.GuardRobot import GuardRobot
from classes.DeliveryRobot import DeliveryRobot
robot_1 = DeliveryRobot("Dana" ,[0 ,7])
print(robot_1.location)
robot_1.MovableMixin(3 ,5)

print(robot_1.location)
print(robot_1.SpeakableMixin("hey"))
print(robot_1.name)

robot_2 = GuardRobot("Gideon")
print(robot_2.SpeakableMixin("hello"))
print(robot_2.MovableMixin())
print(robot_2.where())