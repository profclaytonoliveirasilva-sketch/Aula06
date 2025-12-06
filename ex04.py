numeros = []
qtde = int(input("Quer testar quantos números? "))
for i in range(qtde):
    numero = int(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)
print(f"Números digitados: {numeros}")
print(f"Maior número digitado na lista: {max(numeros)}")
print(f"Menor número digitado na lista: {min(numeros)}")
print(f"Menor número digitado na lista: {sum(numeros)}")
print(f"Menor número digitado na lista: {len(numeros)}")
#após intervalo
numeros.sort() # ordenar em crescente
print(f"Números em ordem crescente: {numeros}")
numeros.sort(reverse=True) # descrescente
print(f"Números em ordem decrescente: {numeros}")


