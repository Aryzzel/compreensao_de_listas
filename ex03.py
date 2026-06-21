#Considere listas de listas e números. Cada lista, por sua vez, está formada por listas e números, recursivamente. Defina uma função achatar que retorne uma lista plana com todos os números da lista original. Por exemplo, achatar([1, 2, [4, 2], 5, [2, [1, 2, 3], [[1]]], 8]) deverá retornar [1, 2, 4, 2, 5, 2, 1, 2, 3, 1, 8]. Dê duas versões, uma sem compreensões e outra com compreensões. A versão com compreensões não precisa retornar os elementos na ordem em que aparecem os números de esquerda à direita.

def achatarCompreensao(entrada):
    return  [n for n in entrada if not isinstance(n, list)] + [n for lista in entrada if isinstance(lista, list) for n in achatarCompreensao(lista) ]

def achatar(entrada):
    achatada = []
    for item in entrada:       
        if isinstance(item,list):
            achatada.extend(achatar(item))                   
        else:
            achatada.append(item)
    return achatada
        
    


print (achatarCompreensao([1, 2, [4, 2], 5, [2, [1, 2, 3], [[1]]], 8]))
print (achatar([1, 2, [4, 2], 5, [2, [1, 2, 3], [[1]]], 8]))


