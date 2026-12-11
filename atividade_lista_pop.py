"""10)	Se encontrar o Kraken, você perde todos seus tesouros e uma quantidade aleatória de piratas (Ex: 3 a 5)
11)	Se encontrar náufragos, você ganha uma quantidade aleatória de piratas (Ex:1 a 5) e o tesouro “lindas mulheres”
12)	Se encontrar um barco cargueiro, você ganha os tesouros: suprimento, ouro de comércio e lindas mulheres,
além de os tripulantes que não morreram virarem seus piratas (Ex: 1 a 5)
13)	Se você encontrar as sereias e tiver lindas mulheres à bordo, elas te salvarão do seu canto hipnotizador.
Senão, metade dos homens se jogam ao mar e viram jantar de sereia."""

import random
quantidade_piratas = random.randint(0,5)
tesouros = []
encontros = ["barco cargueiro", "marinha", "barco cargueiro", "kraken", "naufragos", "barco cargueiro", "sereias", "piratas"]
while quantidade_piratas >= 0 and len(tesouros) < 10:
    print(f"Temos {quantidade_piratas} piratas e {tesouros} tesouros.")
    sorteio_encontro = random.randint(0,len(encontros)-1)
    if encontros[sorteio_encontro] == "marinha":
        sorteio_piratas = random.randit(0,2)
        quantidade_piratas -= sorteio_piratas
        print(f"Você encontrou a Marinha, na batalha acabou perdendo {sorteio_piratas}.")
    elif encontros[sorteio_encontro] == "kraken":
        tesouros.clear()
        sorteio_piratas = random.randit(3,5)
        quantidade_piratas -= sorteio_piratas
        print(f"Você encontrou o Kraken, o destino não está a seu favor, acaba de perder todo o Tesouro e {sorteio_piratas} tripulantes.")
    elif encontros[sorteio_encontro] == "naufragos":
        sorteio_piratas = random.randit(1,5)
        quantidade_piratas += sorteio_piratas
        tesouros.append("lindas mulheres")
        print(f"Você teve sorte! Encontrou um naufrágio e {sorteio_piratas} tripulantes foram adicionados a sua equipe, e você ganhou o tesouro Lindas mulheres.")
    elif encontros[sorteio_encontro] == "barco cargueiro":
        tesouros.append("suprimento")
        tesouros.append("ouro de comércio")
        tesouros.append("lindas mulheres")
        sorteio_piratas = random.randit(1,5)
        quantidade_piratas += sorteio_piratas
        print(f"Parabéns tirou a sorte grande e saqueou o barco cargueiro! Teve {sorteio_piratas} adicionados a tripulação e ganhou os tesouros: suprimento, ouro de comércio e lindas mulheres.")
    elif encontros[sorteio_encontro] == "sereias":
        print("eu sou o melhor")
