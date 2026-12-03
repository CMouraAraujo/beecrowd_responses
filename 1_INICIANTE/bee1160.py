# cidade A sempre menor que cidade B
tests_cases_qtt = int(input())

for _ in range(tests_cases_qtt):
    PA, PB, G1, G2 = map(float, input().split())
    years_count = 0
    while PA <= PB:
        
        PA = int(PA + (PA*(G1/100)))
        PB = int(PB + (PB*(G2/100)))
        years_count+=1
        if years_count>100:
            print("Mais de 1 seculo.")
            break
    if years_count <= 100:
        print(f"{years_count} anos.")
            