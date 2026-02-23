import math
a = 4
b = -12
c = 0
D = b*b - 4*a*c
if D > 0:
	print("Two solution(s) exists.....")
	x1 = (-b + math.sqrt(D))/(2*a)
	x2 = (-b - math.sqrt(D))/(2*a)
	print(f"{x1}\n{x2}")

elif D==0:
	print("One solution exist....")
	x1 = (-b + math.sqrt(D))/(2*a)
	print(x1)

else:
	print("No solution found")

