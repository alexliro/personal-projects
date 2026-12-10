import math

datos = [2, 1, 1, 2, 2, 1, 2, 2, 1, 2, 4, 4, 4, 3, 3, 4, 3, 3, 4, 4, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 3, 3, 5, 9, 10, 9, 11, 12, 11, 12, 11, 13, 14, 14, 14, 13, 14, 14]
menor = datos[0]
mayor = datos[0]

n_clases = 7

for numero in datos[1:]:
    if menor > numero:
        menor = numero
    if mayor < numero:
        mayor = numero
        
n_datos = len(datos)

print("\nEl número de datos es:", n_datos)

print("\nEl más pequeño es:", menor)
print("El más grande es:", mayor)

rango = mayor - menor
print("\nEl rango es:", mayor, "-", menor, "=", rango)

intervalo = (rango+1) / n_clases
print("\nEl intervalo es:", rango, "+", 1, "/", n_clases, "=", intervalo)

# Si el intervalo NO es entero, redondeamos hacia arriba
if not intervalo.is_integer():  # verifica si tiene decimales
    print("El intervalo NO es entero, redondeamos")
    intervalo = int(intervalo) + 1
else:
    intervalo = int(intervalo)  # ya es entero, no sumamos
    print("El intervalo es entero")

print("\nEl intervalo ajustado es:", intervalo)

#clases: tiene que quedar asi: clase1[i] "----" clase2[i] 
clases1 = []
clases2 = []
clases1.append(menor)
clases2.append(menor + intervalo - 1)

#clases
print("\nClases")
print(clases1[0], "----", clases2[0])
for i in range(1, n_clases):
    clases1.append(clases1[i-1] + intervalo)
    clases2.append(clases2[i-1] + intervalo)
    #lista de clases
    print(clases1[i], "----", clases2[i])

#frecuencia entre clases
print("\nFrecuencia entre clases")
frec = []
for i in range(0, n_clases):
    frec.append(0)
    for j in range(0, n_datos):
        if datos[j] >= clases1[i] and datos[j] <= clases2[i]:
            frec[i] = frec[i] + 1
    print(frec[i])

#suma de frecuencias
print("\nSuma de frecuencias")
suma_frec = 0
for i in range(0, n_clases):
    print(suma_frec, "+", frec[i], "=", suma_frec + frec[i])
    suma_frec = suma_frec + frec[i]
print("\nSuma de frecuencias:", suma_frec)

#X
print("\nX: (clase1 + clase2) / 2")
x = []
for i in range(0, n_clases):
    print(clases1[i], "+", clases2[i], "=", clases1[i] + clases2[i], "/", "2", "=", (clases1[i]+clases2[i])/2)
    #si el resultado es entero, lo convierte a entero
    valor = (clases1[i] + clases2[i]) / 2
    # Si es entero, lo guardamos como int; si no, lo dejamos como float
    if valor.is_integer():
        valor = int(valor)
        
    x.append(valor)
    print(x[i])
    
#suma de X
print("\nSuma de X")
suma_x = 0
for i in range(0, n_clases):
    print(suma_x, "+", x[i], "=", suma_x + x[i])
    suma_x = suma_x + x[i]
print("\nSuma de X:", suma_x)

print("\nProporcion: (frec/n_datos)")
proporcion = []
for i in range(0, n_clases):
    valor = frec[i]/n_datos
    print(frec[i], "/", n_datos, "=", (frec[i]/n_datos))
    proporcion.append(math.trunc(valor * 1000) / 1000)
    print(proporcion[i])
    
#suma de proporciones
print("\nSuma de proporciones")
suma_prop = 0
for i in range(0, n_clases):
    print(suma_prop, "+", proporcion[i], "=", suma_prop + proporcion[i])
    suma_prop = suma_prop + proporcion[i]
    
print("\nSuma de proporciones:", suma_prop)

#porcentaje
print("\nPorcentaje: (proporcion * 100)")
porcentaje = []
for i in range(0, n_clases):
    valor = proporcion[i]*100
    print(proporcion[i], "*", 100, "=", (proporcion[i]*100))
    porcentaje.append(math.trunc(valor * 1000) / 1000)
    print(porcentaje[i])

#suma de porcentajes
print("\nSuma de porcentajes")
suma_porcentaje = 0
for i in range(0, n_clases):
    print(suma_porcentaje, "+", porcentaje[i], "=", suma_porcentaje + porcentaje[i])
    suma_porcentaje = suma_porcentaje + porcentaje[i]
    
print("\nSuma de porcentajes:", suma_porcentaje)

#Fa
print("\nFa: Suma de frecuencias de forma ascendente o descendente y tiene que dar el mismo numero que num de datos")
print("Como quieres ordenarlo? Asendente o descendente?")
orden = input("Asendente o descendente? ")
if orden == "a":
    print("Ordenando por asendente")
    Fa = []
    Fa.append(n_datos)
    for i in range(1, n_clases):
        print(Fa[i-1], "-", frec[i - 1], "=", Fa[i-1] - frec[i - 1])
        Fa.append(Fa[i-1] - frec[i - 1])
else:
    print("Ordenando por descendente")
    Fa = []
    Fa.append(frec[0])
    print(Fa[0])
    for i in range(1, n_clases):
        print(Fa[i-1], "+", frec[i], "=", Fa[i-1] + frec[i])
        Fa.append(Fa[i-1] + frec[i])
        print(Fa[i])
        
#suma de Fa
print("\nSuma de Fa")
suma_Fa = 0
for i in range(0, n_clases):
    print(suma_Fa, "+", Fa[i], "=", suma_Fa + Fa[i])
    suma_Fa = suma_Fa + Fa[i]
print("\nSuma de Fa:", suma_Fa)
#Fx
print("\nFx: ")
Fx = []
for i in range(0, n_clases):
    print(frec[i], "*", x[i], "=", frec[i] * x[i])
    Fx.append(frec[i]*x[i])
    print(Fx[i])
    
#suma de Fx
print("\nSuma de Fx")
suma_Fx = 0
for i in range(0, n_clases):
    print(suma_Fx, "+", Fx[i], "=", suma_Fx + Fx[i])
    suma_Fx = suma_Fx + Fx[i]
print("\nSuma de Fx:", suma_Fx)

# Media simple
valor = suma_x / n_datos
media_simple = math.trunc(valor * 1000) / 1000
print("\nMedia simple:", suma_x, "/", n_datos, "=", media_simple)

#mediana simple

#moda simple

#Localizacion de la media
Lmd = (n_datos + 1) / 2
print("\nLocalización de la media:", n_datos, "+", 1, "/", 2, "=", Lmd)

#localizar en que fila esta el valor mas cercano de lmd en la lista de Fa
fila = 0
for i in range(0, n_clases):
    if Fa[i] >= Lmd and Fa[i] < Lmd + 1:
        print("La fila de la media es:", i + 1)
        fila = i
        break

#mostrar fila de la tabla
print("\n", clases1[fila], "----", clases2[fila], frec[fila], x[fila], proporcion[fila], porcentaje[fila], Fa[fila], Fx[fila])


#Media poblacional
valor = suma_Fx / n_datos
media_poblacional = math.trunc(valor * 1000) / 1000
print("\nMedia poblacional:", suma_Fx, "/", n_datos, "=", suma_Fx / n_datos)
print("μ:", media_poblacional) #se confirma el resultado

#1ra desviacion
print("\n1ra desviacion")
primera_desviacion = []
for i in range(0, n_clases):
    print(x[i], "-", media_poblacional, "=", x[i] - media_poblacional)
    valor = x[i] - media_poblacional
    primera_desviacion.append(math.trunc(valor * 1000) / 1000)
    print(primera_desviacion[i])

#fχ de la primera desviacion
print("\nfχ 1ra desviacion")
fx_primera_desviacion = []
for i in range(0, n_clases):
    print(frec[i], "*", primera_desviacion[i], "=", frec[i] * primera_desviacion[i])
    valor = frec[i] * primera_desviacion[i]
    fx_primera_desviacion.append(math.trunc(valor * 1000) / 1000)
    print(fx_primera_desviacion[i])

#2ra desviacion
print("\n2ra desviacion")
segunda_desviacion = []
for i in range(0, n_clases):
    print(x[i], "-", x[fila], "=", x[i] - x[fila])
    valor = x[i] - x[fila]
    segunda_desviacion.append(math.trunc(valor * 1000) / 1000)
    print(segunda_desviacion[i])

#fχ de la segunda desviacion
print("\n2ra desviacion fχ")
fx_segunda_desviacion = []
for i in range(0, n_clases):
    print(frec[i], "*", segunda_desviacion[i], "=", frec[i] * segunda_desviacion[i])
    valor = frec[i] * segunda_desviacion[i]
    fx_segunda_desviacion.append(math.trunc(valor * 1000) / 1000)
    print(fx_segunda_desviacion[i])

#tercera desviacion d 2da/intervalo
print("\n3ra desviacion o d")
d = []
for i in range(0, n_clases):
    print(segunda_desviacion[i], "/", intervalo, "=", segunda_desviacion[i] / intervalo)
    d.append( segunda_desviacion[i] / intervalo)
    print(d[i])
    
#fd 
print("\nfd")
fd = []
for i in range(0, n_clases):
    print(frec[i], "*", d[i], "=", frec[i] * d[i])
    fd.append(frec[i] * d[i])
    print(fd[i])

print("\n")
# Encabezado con anchos fijos
print(f"{'Clases':<15}{'F':<8}{'X':<10}{'Proporción':<12}{'%':<10}{'Fa':<8}{'Fx':<8}{'1ra desv':<10.3}{'fx':<10.3}{'2ra desv':<10.3}{'fx':<10.3}{'d':<10.3}{'fd':<10.3}")

# Filas
for i in range(n_clases):
    clase = f"{clases1[i]} ---- {clases2[i]}"
    print(f"{clase:<15}{frec[i]:<8}{x[i]:<10.3f}{proporcion[i]:<12.3f}{porcentaje[i]:<10.3f}{Fa[i]:<8}{Fx[i]:<8}{primera_desviacion[i]:<10.3f}{fx_primera_desviacion[i]:<10.3f}{segunda_desviacion[i]:<10.3f}{fx_segunda_desviacion[i]:<10.3f}{d[i]:<10.3f}{fd[i]:<10.3f}")

#mostrar las sumas 
print("\nƐF:", suma_frec, " ƐX:", suma_x, " ƐP:", suma_prop, " Ɛ%:", suma_porcentaje," ƐFx:", suma_Fx, " ƐFa:", suma_Fa)

#media simple 
valor = suma_x / n_datos
media_simple = math.trunc(valor * 1000) / 1000
print("\nMedia simple:", suma_x, "/", n_datos, "=", media_simple)
#mediana simple
mediana_simple = 0

#moda simple
moda_simple = 0

for i in range(0, n_clases):
    if frec[i] > moda_simple:
        moda_simple = frec[i]
        
print("\nModa simple:", moda_simple)

#Media poblacional
valor = suma_Fx / n_datos
media_poblacional = math.trunc(valor * 1000) / 1000
print("\nMedia poblacional:", suma_Fx, "/", n_datos, "=", suma_Fx / n_datos)
print("μ:", media_poblacional) #se confirma el resultado

# Media geometrica
valor = math.prod(x) ** (1 / n_clases)
media_geometrica = math.trunc(valor * 1000) / 1000
print("\nMedia geometrica: ", math.prod(x), "^(1/", n_clases, ")=", math.prod(x) ** (1 / n_clases))
print("MG:", media_geometrica)

# Media cuadratica
valor = math.sqrt(sum([valor**2 for valor in x]) / n_datos)
media_cuadratica = math.trunc(valor * 1000) / 1000
print("\nMedia cuadratica: ", math.sqrt(sum([valor**2 for valor in x]) / n_datos))
print("MC:", media_cuadratica)

# Media armonica
suma_inversos = sum([1/valor for valor in x])
valor = n_datos / suma_inversos
media_armonica = math.trunc(valor * 1000) / 1000
print("\nMedia armonica: ", n_datos, "/", suma_inversos, "=", n_datos / suma_inversos)
print("H:", media_armonica)

#localizacion mediana
print("\nLocalización de la mediana(Lmd): ", Lmd)

#Media real
print("\nMedia real ")
if clases1[fila] == 0:
    Livt = 0
else:
    Livt = clases1[fila] - 0.5
media_real = Livt + (((n_datos/2) - Fa[fila + 1]) / frec[fila]) * intervalo
#mostrar proedimientos
print(n_datos, "/", 2, "=", n_datos/2, "-", Fa[fila + 1], "=", n_datos/2 - Fa[fila + 1])
print("\nMedia real:", Livt, "+", ((n_datos/2) - Fa[fila + 1]), "/", frec[fila], "*", intervalo, "=", media_real)
#Moda real
print("\nModa real:")
Lmot = Livt 
print("Lmot pasa a ser lo mismo que livt:", Lmot)
da = frec[fila] - frec[fila - 1]
print("Da:", frec[fila],  "-", frec[fila - 1], "=", da)
db = frec[fila] - frec[fila + 1]
print("Db:", frec[fila], "-", frec[fila + 1], "=", db)

moda_real = Lmot + (da / (db + da)) * intervalo
print("Moda real:", Lmot, "+", da, "/", db, "+", da, "*", intervalo, "=", moda_real)