
class Cylinder:
    def __init__(self, radius=1.0, height=1.0):
        self.radius = radius
        self.height = height
    def total_area(self):
        return 2*3.14*self.radius*(self.height + self.radius)
    def volume(self):
        return 3.14*self.radius**2*self.height  
a,b=list(map(float,input().split()))
cyl=Cylinder(a,b)
print(f"Total_area: {cyl.total_area():.2f}, Volume: {cyl.volume():.2f}")
