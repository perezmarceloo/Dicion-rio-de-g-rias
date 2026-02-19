meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            '67': 'Farma muita aura, sigma.',
            'Sigma': 'Sujeito que farma aura, um macho alfa, etc.',
            'Aura': 'Crédito social, pontos que deixa alguém descolado ou legal.',
            }
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
if word in meme_dict.keys():
    # O que devemos fazer se a palavra for encontrada?
    print(meme_dict[word])
    # O que devemos fazer se a palavra não for encontrada?
else:
    print('Erro 404! Palavra não encontrada')
