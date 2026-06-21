#Gere uma lista contendo o tamanho de cada palavra. Ex de entrada: ["python", "java", "javascript", "c"]

def tamanhoCada(lista):
    return [len(palavra) for palavra in lista]

print(tamanhoCada(["python", "java", "javascript", "c","lua"]))