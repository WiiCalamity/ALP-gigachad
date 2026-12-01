#!/bin/python

"""
1. [G60000001] Leia um vetor V com 20 números inteiros e escreva seus elementos na ordem de
leitura. Em seguida, escreva, na mesma ordem, os elementos que são múltiplos de 3 ou de 5.
Cada elemento que satisfizer a condição deve ser escrito uma única vez por ocorrência, mesmo
que seja múltiplo de ambos.
"""
vetorV = [input() for i in range(20)]
print(vetorV)

for valor in vetorV:
        if (valor % 3 == 0) or (valor % 5 == 0):
                print(valor)




"""
2. [G60000007] Leia um vetor com 10 números reais distintos. Escreva, nesta ordem, a diferença
entre o maior e o menor valor, a posição do menor e a posição do maior. A primeira posição é
1.
"""






"""
3. [G60000015] Faça um algoritmo que leia um vetor de 10 posições (valores reais), onde cada
elemento representa uma temperatura em graus Kelvin. Em seguida, preencha outro vetor com
a mesma quantidade de posições, com as temperaturas convertidas para Celsius. Use TC = TK
- 273.15. Após a conversão, escreva, na ordem de leitura, o vetor contendo as temperaturas
em Celsius.





"""
4. [G60000020] Leia os 10 números reais do vetor A e, em seguida, os 15 números reais do vetor
B. Preencha um vetor C com os elementos de A seguidos dos de B, mantendo a ordem de
leitura e todas as ocorrências. Escreva os 25 elementos de C.
"""