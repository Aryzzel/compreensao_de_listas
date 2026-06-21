#Crie uma lista com todos os números primos de 1 a n

def ehPrimo(n):
    if n <= 1:
        return False
    elif n == 2:
        return True
    elif n % 2 == 0:
        return False
    else:
        for i in range(3,n,2):
            if n % i == 0:
                return False
        return True
def primosAteN(n):
    return [n for n in range(1,n+1) if ehPrimo(n)]

print(primosAteN(1000))

