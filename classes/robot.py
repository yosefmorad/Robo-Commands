class Robot:
    def __init__(self ,name  ):
        self.name = name





    def SpeakableMixin(self ,enter_somthing):
        return enter_somthing


    def MovableMixin(self ,x ,y):
        # location = [0 ,0]
        for i in range(2):
            if i == 0 :
                self.location[i] += x
            else:
                self.location[i] += y




