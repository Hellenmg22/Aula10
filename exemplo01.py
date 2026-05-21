# print('\nMédia por funcionários')
# print(30*'-')

# try:

#     # bloco de instruções
#     total_produzido = float(input('Informe o total das vendas: '))
#     vendedores = float(input('Quantos Vendedores: '))

#     media_por_vendedores = total_produzido / vendedores
#     print(f'Média produzida: {media_por_vendedores}')

# except ValueError:
#     print('\nErro - Informe apenas números.')
# -------------------------------------------------------------------
# print('\nMédia por funcionários')
# print(30*'-')

# try:

#     # bloco de instruções
#     total_produzido = float(input('Informe o total das vendas: '))
#     vendedores = float(input('Quantos Vendedores: '))

#     media_por_vendedores = total_produzido / vendedores
#     print(f'Média produzida: {media_por_vendedores}')

# except ValueError:
#     print('\nErro - Informe apenas números.')

# except ZeroDivisionError:
#     print('\nErro - Não digite zero para o vendedor.')
# -------------------------------------------------------------------


for i in range(3):
    print('\nMédia por funcionários')
    print(30*'-')

    try:

        # bloco de instruções
        total_produzido = float(input('Informe o total das vendas: '))
        vendedores = float(input('Quantos Vendedores: '))

        media_por_vendedores = total_produzido / vendedores
        print(f'Média produzida: {media_por_vendedores}')

    except ValueError:
        print('\nErro - Informe apenas números.')

    except ZeroDivisionError:
        print('\nErro - Não digite zero para o vendedor.')
    
    except KeyboardInterrupt:
        print('\nPrograma encerrado pelo usuário.')
        exit()