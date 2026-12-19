# day3:
def area_of_circle(r):
    pi = 3.14159
    area = pi * r * r
    return area
r = int(input("Enter the radius of the circle: "))
print("Area of circle:", area_of_circle(r))

def celcius_to_fahrenheit(c):
    f = (c * 9/5) + 32
    return f
c = int(input("Enter temperature in Celsius: "))
print("Temperature in Fahrenheit:", celcius_to_fahrenheit(c))

def simple_interest(p, r, t):
    si = (p * r * t) / 100
    return si
p = int(input("Enter principal amount: "))
r = int(input("Enter rate of interest: "))
t = int(input("Enter time in years: "))
print("Simple interest:", simple_interest(p, r, t))