def calcule_imc(peso, altura):
    imc = peso / (altura **2)
    return imc


while True:
    try:
        print('\nNovo Cálculo IMC')

        peso = float(input('Informe o seu peso(kg): '))
        altura = float(input('Informe a sua altura (m): '))

        imc = calcule_imc(peso, altura)

    except ZeroDivisionError:
        print('\nErro - Não digite zero peso/altura.')

    else:
        print(f'\nIMC: {imc}')
        match imc:
            case imc if imc < 16.9:
                print('Muito abaixo do peso')
            case imc if imc <= 18.4:
                print('Abaixo do peso')
            case imc if imc <= 24.9:
                print('Peso normal')
            case imc if imc <= 29.9:
                print('Acima do peso')
            case imc if imc <= 34.9:
                print('Obesidade grau I')
            case imc if imc <= 40:
                print('Obesidade grau II')
            case imc if imc > 40:
                print('Obesidade grau III')
    
    finally:
        print('\nCálculo finalizado! Cuide-se!')

    continuar = input('\nDeseja contiuar? [S/N]:').strip().upper()
    if continuar != 'S': 
        break