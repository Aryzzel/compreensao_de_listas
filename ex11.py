#Dada uma lista com as notas de todos os alunos de uma turma, retorne a quantidade de alunos acima da média, que é 5

def maiorQue5(lista):
    return len([n for n in lista if n > 5])

print(maiorQue5([1,2,3,4,5,6,7,8,9,6,4,4,5,8,6,8,7,5,3,2,1]))
