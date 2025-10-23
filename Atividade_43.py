# Contador de Cliques em um Botão (Simulado)
# Simule um contador que pergunte quantas vezes o botão foi clicado e mostre mensagens como “Clique 1 registrado”, “Clique 2 registrado” até o número informado.
vezes_clicadas= int(input("Insira a quantidade de vezes que o botão foi clicado: "))
vezes = 0 
while vezes <= vezes_clicadas:
    print(f"Clique {vezes} registrado")
    vezes += 1