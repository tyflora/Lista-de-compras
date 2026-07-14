
import os



lista = []
while True:
        
        print('selecione uma opção')
        opcao = input('[I]nserir  [A]apagar [l]istar: ').lower()
        print(opcao)


        if opcao == 'i':
                os.system('cls')
                valor = input('Valor: ')
                lista.append(valor)
        
        elif opcao == 'a':
                indice_str = input(
                        'Escolha o índice para apagar: '
                )

                try:
                        indice = int(indice_str)
                        del lista[indice]
                except ValueError:
                        print('Não foi possivel apagar esse índice.')
                except IndexError:
                        print("Não existe na lista ")
                except Exception:
                        print('Erro desconhecido')

        elif opcao == 'l':
                os.system('cls')

                if len(lista) == 0:
                        print('Nada pra listar')
                for i, valor in enumerate(lista):
                        print(i, valor)
        else:
                print('Por favor digite apenas I, A ou L')
        
