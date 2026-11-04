def numEhPrimo(num):
    if num <= 1:
        return False
    for divisor in range(3, num, 2):
        if num % divisor == 0:
            return False
    return True

print(numEhPrimo(1))
print(numEhPrimo(2))
print(numEhPrimo(3))
print(numEhPrimo(4))
print(numEhPrimo(5))
print(numEhPrimo(6))
print(numEhPrimo(7))
print(numEhPrimo(8))
print(numEhPrimo(9))
print(numEhPrimo(10))
print(numEhPrimo(11))