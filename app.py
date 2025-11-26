import random

banco_palavras = ["abacate",
    "abacaxi",
    "abiu",
    "acerola",
    "ameixa",
    "amora",
    "atemoia",
    "banana",
    "berinjela",
    "cacau",
    "caju",
    "caqui",
    "carambola",
    "cereja",
    "ciriguela",
    "coco",
    "cupuaçu",
    "damasco",
    "figo",
    "framboesa",
    "goiaba",
    "graviola",
    "groselha",
    "jabuticaba",
    "jaca",
    "jenipapo",
    "kiwi",
    "laranja",
    "lichia",
    "manga",
    "melancia",
    "mirtilo",
    "morango",
    "pequi",
    "pitanga",
    "pitaya",
    "seriguela",
    "tamarindo",
    "tangerina",
    "tomate",
    "uva"]

palavra = random.choice(banco_palavras)

chuteCerto = ['_'] * len(palavra)

tentativas = 10

while tentativas > 0:
    print('\nPalavra: ' + ' '.join(chuteCerto))
    
    chute = input('Insira uma letra para tentar adivinhar: ').lower()
    
    if chute in palavra:
        for i in range(len(palavra)):
            if palavra[i] == chute:
                chuteCerto[i] = chute
        print('\nBom chute!')
    
    else:
        tentativas -= 1
        print('\nChutou errado! Tente de novo. Tentativas restantes: ' + str(tentativas))
    
    if '_' not in chuteCerto:
        print('\nParabéns!! Você acertou a palavra: ' + palavra)
        break

if tentativas == 0 and '_' in chuteCerto:
    print('\nSuas tentativas acabaram! A palavra era: ' + palavra)

