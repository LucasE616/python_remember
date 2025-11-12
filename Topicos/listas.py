lista_numeros = [7, 8, 9]
lista_nomes = ['Ana', 'Bia', 'Carlos']
lista_mista = [1, 'Olá', 3.14, True]

print(f'lista_numeros original: {lista_numeros}')
print(f'Primeira posição: {lista_numeros[0]}')
print(f'Segunda posição: {lista_numeros[1]}')
print(f'Terceira posição: {lista_numeros[2]}')

print(f'lista_nomes original: {lista_nomes}')
lista_nomes.append('Lucas')
print(f'lista_nomes após adicionar um nome: {lista_nomes}')


# ==============================================================
#                MÉTODOS DE LISTAS EM PYTHON
# ==============================================================
# Método    | Parâmetros     | Resultado   | Descrição
# --------------------------------------------------------------
# append    | item           | mutador     | Acrescenta um novo item no final da lista
# insert    | posição, item  | mutador     | Insere um novo item na posição dada
# pop       | nenhum         | híbrido     | Remove e retorna o último item
# pop       | posição        | híbrido     | Remove e retorna o item da posição
# sort      | nenhum         | mutador     | Ordena a lista
# reverse   | nenhum         | mutador     | Ordena a lista em ordem reversa
# index     | item           | retorna idx | Retorna a posição da primeira ocorrência do item
# count     | item           | retorna ct  | Retorna o número de ocorrências do item
# remove    | item           | mutador     | Remove a primeira ocorrência do item
# ==============================================================
