class QuantidadeDivergenteException(Exception):
    pass

while True:
    
    mary = 0
    john = 0
    quantity = int(input())
    
    if quantity == 0:
        break
    else:
        try:
            list_results = list(int(val) for val in input().split())
            if len(list_results) != quantity:
                raise QuantidadeDivergenteException
        except QuantidadeDivergenteException:
            break
        for result in list_results:
            if result == 0:
                mary+=1
            elif result == 1:
                john+=1
    
    print(f"Mary won {mary} times and John won {john} times")