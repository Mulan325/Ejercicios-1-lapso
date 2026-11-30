nombre=input("cual es tu nombre?")
nota=int(input("cual es tu nota?"))

if nota>=18:
	print("rendimiento sobresaliente")
elif nota>=14:
	print("rendimiento bueno")
elif nota>=10:
	print("aprobado minimo")
else:
	print("reprobado")