
# 20 exemplos de loops em Python

# 1. Contagem de 1 a 10
for i in range(1, 11):
    print(i)

# 2. Contagem regressiva
for i in range(10, 0, -1):
    print(i)

# 3. Loop while contando até 5
x = 1
while x <= 5:
    print(x)
    x += 1

# 4. Mostrar somente números pares de 0 a 20
for i in range(0, 21, 2):
    print(i)

# 5. Somar números de 1 a 100
soma = 0
for i in range(1, 101):
    soma += i
print(soma)

# 6. Loop percorrendo uma lista
frutas = ["maçã", "banana", "uva"]
for fruta in frutas:
    print(fruta)

# 7. Loop com break
for i in range(10):
    if i == 5:
        break
    print(i)

# 8. Loop com continue
for i in range(10):
    if i == 5:
        continue
    print(i)

# 9. Loop infinito com condição de parada
# (desative ao executar se não quiser loop infinito)
# while True:
#     comando = input("Digite 'sair' para parar: ")
#     if comando == "sair":
#         break

# 10. Tabuada do 7
for i in range(1, 11):
    print(f"7 x {i} = {7*i}")

# 11. Percorrer string letra por letra
texto = "Python"
for letra in texto:
    print(letra)

# 12. Loop com índice
lista = ["A", "B", "C"]
for i in range(len(lista)):
    print(i, lista[i])

# 13. Loop aninhado
for i in range(3):
    for j in range(3):
        print(i, j)

# 14. Contar quantas vezes aparece um número
nums = [1, 2, 3, 2, 2, 5]
print(nums.count(2))

# 15. Imprimir números de 0 a 50 pulando 3
for i in range(0, 51, 3):
    print(i)

# 16. Mostrar quadrados de 1 a 10
for i in range(1, 11):
    print(i, "→", i*i)

# 17. Somar somente números pares
s = 0
for i in range(1, 51):
    if i % 2 == 0:
        s += i
print(s)

# 18. Repetir frase 5 vezes
for _ in range(5):
    print("Estudando Python!")

# 19. Loop percorrendo dicionário
pessoa = {"nome": "Carlos", "idade": 17}
for chave, valor in pessoa.items():
    print(chave, ":", valor)

# 20. Loop reverso em lista
lista = [10, 20, 30, 40]
for item in reversed(lista):
    print(item)
