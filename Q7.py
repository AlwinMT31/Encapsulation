# 7. Create a Mobile class where battery percentage is private and decreases when used.


class Mobile:
    def __init__(self,battery):
        self.battery = battery

    def usage(self,time):
        for i in range(time):
            self.battery-=1

            if self.battery<0:
                self.battery = 0
                break
                
        return self.battery
    
m = Mobile(100)
print(m.usage(90))
print(m.usage(110))

