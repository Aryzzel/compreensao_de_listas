#Defina a função descendentes que pega uma árvore genealógica e retorna todos os descendentes da raiz. Utilize compreensões.

def descendentes(arvore,) :
  if arvore[1] == [] :
    return []
  else :
    return [ pai for pai, desc in arvore[1] ] + [desc for tupla in arvore[1] for desc in descendentes(tupla) ]

  
  
arv = ( "Maria", [ ("Joana", [ ("Lucio", []), ("Jõao", []) ]),("Pedro",[]),("Patricia", [ ("Marina", [ ("Marcelo", []), ("Tomás", [])])]),("Marcos",[])])

print(descendentes(arv))