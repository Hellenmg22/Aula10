def calcula_multa(e, mu):
    m = e * mu
    return m 

LIMITE = 100
MULTA = 4.00

try:
    peso = float(input('Informe o peso: '))

except ValueError:
    print('\nErro - Digite um valor válido!')

else: 
    if peso > LIMITE:
        excedente = peso - LIMITE
        vl_multa = calcula_multa(excedente, MULTA)
        print(f'Excesso de Peso. O valor da multa é R$ {vl_multa:.2f}')
    else:
        print(f'Sem multa à pagar. O peso pescado foi {peso:.2f} Kg')

finally:
    print('\nPesca finalizada, até a próxima semana!')