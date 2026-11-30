costo_curso=30.0
nombre=input("ingresar nombre")
monto_abonado=int(input("ingrese el monto"))

if monto_abonado>=costo_curso:
 vuelto=monto_abonado-costo_curso
 print(f"felicitaciones pago completado")
 print(f"su vuelto a entregar es {vuelto}")
else:
 faltante=costo_curso-monto_abonado
 print(f"su estatus actual es deudor")
 print(f"le hacen falta {faltante} para completar su pago")