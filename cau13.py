a,b,c=sorted(list(map(int,input().split())))
class Triangle:
      def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
      def get_area(self):
          p=(self.a+self.b+self.c)/2
          return (p*(p-self.a)*(p-self.b)*(p-self.c))**0.5
      
tri=Triangle(a,b,c)
if a+b>c:
    print(f" {tri.double_get_area():.2f}")

else: print("invalid")
