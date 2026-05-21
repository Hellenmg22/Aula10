print('\nSaldo em disponível')
print(30*'-')

total_disponivel = 1000

try:
    print(f'Valor disponível para saque: {total_disponivel}')
    total_saque = float(input('Informe quanto deseja sacar: '))

    valor_restante = total_disponivel - total_saque

    if total_saque > total_disponivel:
        print('\nErro - Saldo insuficiente!')

    elif total_saque < 10: 
        print('\nErro - Saque mínimo de R$ 10,00')
    
    elif total_saque != int(total_saque):
        print('\nErro - Caixa eletrônico não aceita valor quebrado.')

    elif total_saque % 10 != 0:
        print('\nInforme valores múltiplos de 10.')

    else:
        print(f'Saldo em conta: {valor_restante}')

except Exception as e:
    print('\nErro Inesperado! {e}')

except ValueError:
    print('\nErro - Digite um valor válido!')

finally:
    print('\nPrograma Finalizado!')
#-------------------------------------------------------------------