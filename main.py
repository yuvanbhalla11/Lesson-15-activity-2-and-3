r= float(input("Enter a radius:"))
def circle_circumference(r):
   return 2*3.4*r
print(circle_circumference(9))
def weather_condition():
   print("weather is pleasent in",spring)
   print("weather is same in",autumn)
spring="autmn"
autumn= "winter"
weather_condition()
def add(P,Q):
   return P+Q
def subtract(P,Q):
   return P-Q
def multipy(P,Q):
   return P*Q
def divide(P,Q):
   return P/Q
print("Please select opreation.")
print("a.add")
print("a.subtract")
print("a.multiply")
print("a.divide")
choice= input("Please enter choice (a/b/c/d)")
num_1= int(input("Please enter the first number:"))
num_2= int(input("Please enter second number:"))
if choice== 'a':
    print(num_1, "+",num_2, "=",add(num_1,num_2))
elif choice== 'b':
    print(num_1, "-",num_2, "=",subtract(num_1,num_2))
elif choice== 'c':
    print(num_1, "*",num_2, "=",multipy(num_1,num_2))
elif choice== 'b':
    print(num_1, "-",num_2, "=",subtract(num_1,num_2))
else:
   print("That is an invalid input:")