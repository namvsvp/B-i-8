class complex_num:
    def __init__(self,real,imag):
        self.real=real
        self.imag=imag
    def mutiply(self,other):
        real_part=self.real*other.real - self.imag*other.imag
        imag_part=self.real*other.imag + self.imag*other.real
        return complex_num(real_part,imag_part)
a,b=map(float,input().split())
c,d=map(float,input().split())

    
num1=complex_num(a,b)
num2=complex_num(c,d)

result=num1.mutiply(num2)
print(int(result.real),int(result.imag))