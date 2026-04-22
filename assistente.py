print('Olá, eu sou sua assistente. O que você quer fazer hoje? ')

comando = input ('Digite um comentario: ')

match comando:
    case 'oi':
        print('Oi, como vai você?')
    case 'tchau' | 'sair' | 'fim' | 'exit':
        print('Tchau, foi bom conversar com você!')
    case 'piada':
        print('Sabe qual é o padroeiro das pessoas que trabalham com TI? O São Login')
    case 'clima':
        print('Tá muito quente! deve ter passado de 40 graus!')
    case _:
        print('Desculpe não entendi o comando')