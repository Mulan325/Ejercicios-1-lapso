asistencia = int(input("Porcentaje de asistencia :"))
nota = int(input("Nota final (0-20): "))

if asistencia >= 80:
    	if nota >= 19:
    		print(f"Estatus: Sobresaliente")
    	elif nota >= 14:
    		print(f"Aprobado")
    	elif nota >= 10:
    		print(f"En Recuperación")
    	else:
    		print(f" Reprobado")
else:
 
  print(f"Reprobado")