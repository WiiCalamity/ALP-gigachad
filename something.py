def ex3():
    # <(0w0<) ^(0w0^) (>0w0)>
    conceito = []
    for i in range(20):
        conceito.append(int(input()))
    
    ocorrencias = 0
    for indice in range(len(conceito)):
        if conceito[indice] != conceito[indice+1]:
            print(conceito[indice]*ocorrencias)
            ocorrencias = 0
        ocorrencias += 1

ex3()