# ===== TESTE PYTHON NO VS CODE =====

# 1. Variáveis e tipos
nome = "Maria"
idade = 25
altura = 1.68
ativo = True

print("=== Variáveis ===")
print(f"Nome: {nome}, Idade: {idade}, Altura: {altura}m, Ativo: {ativo}")


# 2. Funções
def saudacao(nome, hora="manhã"):
    return f"Bom(a) {hora}, {nome}!"

print("\n=== Funções ===")
print(saudacao("Carlos"))
print(saudacao("Ana", "tarde"))


# 3. Listas e loops
frutas = ["maçã", "banana", "uva", "laranja"]

print("\n=== Listas ===")
for i, fruta in enumerate(frutas, start=1):
    print(f"  {i}. {fruta}")


# 4. Dicionários
pessoa = {
    "nome": "João",
    "idade": 30,
    "cidade": "Fortaleza"
}

print("\n=== Dicionário ===")
for chave, valor in pessoa.items():
    print(f"  {chave}: {valor}")


# 5. Compreensão de lista
quadrados = [x**2 for x in range(1, 6)]
print("\n=== Compreensão de lista ===")
print(f"Quadrados de 1 a 5: {quadrados}")


# 6. Tratamento de exceções
print("\n=== Exceções ===")
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("Erro: divisão por zero!")
finally:
    print("Bloco finally sempre executa.")


# 7. Classe simples
class Animal:
    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie

    def apresentar(self):
        return f"Eu sou {self.nome}, um(a) {self.especie}."

print("\n=== Classes ===")
dog = Animal("Rex", "cachorro")
cat = Animal("Mimi", "gato")
print(dog.apresentar())
print(cat.apresentar())


# 8. Função com *args e **kwargs
def soma(*numeros):
    return sum(numeros)

print("\n=== *args ===")
print(f"Soma de 1+2+3+4+5 = {soma(1, 2, 3, 4, 5)}")
