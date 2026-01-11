#Creacion de identificadores en pyton 

# Se usa datos ficticios para mayor seguridad, en este porgrama se mostrara la interaccion de los datos del estudiante
# para poder sacar el IMC (Indice de Masa Corporal)y de fenir el estado de peso del estudiante 

# Datos personales del estudiante
nombre_estudiante = "Pablo Tixi"
edad_estudiante = "26"
altura_estudiante = "1.80"
peso_estudiante = "77"

# Conversión a tipos numéricos adecuados
edad = int(edad_estudiante)          
altura = float(altura_estudiante)   
peso = float(peso_estudiante)       

# Cálculo del IMC
imc = peso / (altura ** 2)          

# Determinamos categoría de peso (usa lógica booleana implícita)
if imc < 18.5:
    categoria_peso = "Bajo peso"
elif imc < 25:
    categoria_peso = "Peso normal"
elif imc < 30:
    categoria_peso = "Sobrepeso"
else:
    categoria_peso = "Obesidad"

# Mostramos resultados
print("Informe de Salud del Estudiante")
print(f"Nombre: {nombre_estudiante}")  
print(f"Edad: {edad} años")            
print(f"Altura: {altura} m")
print(f"Peso: {peso} kg")
print(f"IMC: {imc:.2f}")                # Formato con 2 decimales
print(f"Categoría: {categoria_peso}")