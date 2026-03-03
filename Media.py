notaA=float(input('Informe a primeira nota: '))
notaB=float(input('Informe a segunda nota: '))

#calcularmedia
mediafinal = (notaA + notaB) / 2

#verificação
if mediafinal >=6.0:
    print('A Média: %.1f - Aprovado ' % mediafinal)
else:  print('A Média: %.1f - Reprovado ' % mediafinal)
