Nombre= input("cual es tu nombre")
Edad=int(input("cual es tu edad"))
Monto_pagar=float(input ("cual es el monto"))
if Edad<18 or Monto_pagar>=50:   

  Descuento=Monto_pagar*0.15
  Monto_final=Monto_pagar-Descuento
  print(f"felicidades:{Nombre} tienes un descuento tú monto a pagar es:{Monto_final}")
    
else:
  print(f"no tiene descuento tú monto a pagar es:{Monto_pagar}")