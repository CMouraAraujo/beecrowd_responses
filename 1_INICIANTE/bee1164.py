cases = int(input())

for _ in range(cases):
    qtt = 0
    number = int(input())
    from_num = int(number/2)
    for n in range(from_num,0,-1):
        
        if number%n==0:
            qtt+=n
    if qtt == number:
        print(f"{number} eh perfeito")
    else:
        print(f"{number} nao eh perfeito")
        