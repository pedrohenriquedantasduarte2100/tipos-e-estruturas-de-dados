conjunto_a = {1, 2, 3, 4, }
conjunto_b = {3, 4, 5, 6, }

#uniao

uniao = conjunto_a | conjunto_b

print("União:", uniao)

#interseccao

interseccao = conjunto_a & conjunto_b
print("Interseção:", interseccao)

#diferenca

diferenca = conjunto_a - conjunto_b
print("Diferença:", diferenca)

#diferenca simetrica(elementos que estão em um conjunto ou outro, mas não em ambos)

diferenca_simetrica = conjunto_a ^ conjunto_b
print("Diferença Simétrica:", diferenca_simetrica)



