edad=int(input("cual es tu edad?"))

if edad<14:
	print("eres un niño")
elif edad<18:
	print("eres un adolescente")
elif edad<30:
	print("eres un adulto")
else:
	print("eres un adulto mayor")