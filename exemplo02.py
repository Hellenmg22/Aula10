print('\nMédia por funcionários')
print(30*'-')

try:

    # bloco de instruções
    total_produzido = float(input('Informe o total das vendas: '))
    vendedores = float(input('Quantos Vendedores: '))

    media_por_vendedores = total_produzido / vendedores

except Exception as e:
    print('\nErro Inesperado! {e}')

else:
    print('\nDentro do Else')
    print(f'Média produzida: {media_por_vendedores}')

finally:
    print('\nPrograma Finalizado!')
#-------------------------------------------------------------------