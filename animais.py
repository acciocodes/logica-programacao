perguntas = [ ['Seu animal gosta de bananas', 'macaco'] ] #listadentrodeLista, cada item tem duas partes

while True: #loopinfinito - True é semore vdd, entao o jogo nunca para sozinho, só quando o codigo mandar explicitamente com break
    print('Pense em um animal...')

    acertou = False #Começa como False. Vira True só se o programa adivinhar o animal.
    for pergunta in perguntas:   # para pergunta em perguntas
        resposta = input(f'{pergunta[0]} (s/n): ') # pergunta[0] pega o primeiro item da lista, que é a pergunta: pergunta[0] → 'Seu animal gosta de bananas' | pergunta[1] → 'macaco'
        if resposta.lower() == 's': #.lower() converte a resposta para minúsculo — assim S e s funcionam igual
            print(f'Você pensou em {pergunta[1]}!') 
            acertou = True
            break #Se acertou, mostra o animal, marca acertou = True e para o for com break

    if not acertou: #se nao acertou
        animal = input('Desisto! Em qual animal você pensou? ')
        novapergunta = input('Qual pergunta você faria para diferenciar esse animal? ')

        perguntas.append([ novapergunta, animal]) #.append() adiciona a nova pergunta na lista — assim o jogo aprende! 🧠

        resposta = input('Quer jogar novamente? (s/n): ') # Se o usuário não quiser jogar de novo, o break para o while True e o jogo encerra.
        if resposta.lower() != 's': #veja o diferente != de sim.
            print('Ok! Foi bom jogar com você!')
            break #stoploop