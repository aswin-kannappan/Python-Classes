# this program is related to destructors 
class Robot:
    def __init__(self, name, speed=0.4):
        self.name = name
        self.speed = speed

    def status(self):
        return f"{self.name}: {self.__dict__}"


r = Robot("Alpha")
print("attributes:", r.status())
del r.speed
print("after del:", r.status())


class Probe:
    def __init__(self, pid):
        self.pid = pid
        print("created", self.pid)

    def ping(self):
        print("ping from", self.pid)

    def __del__(self):
        print("destroyed", self.pid)


p = Probe(1)
q = p
del p
print("q still works:", q.pid)
q.ping()
del q
print("end of demo")