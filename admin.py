usuario=input("cual es tu usuario?")
clave=input ("cual es la clave?")
 
if usuario=="admin" and clave=="python":
  print ("acceso concedido admin")
 
elif usuario=="alumno" and clave=="curso":
  print("acceso concedido alumno")
 
else:
  print("usuario no registrado")