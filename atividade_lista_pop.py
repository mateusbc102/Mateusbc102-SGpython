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
        for tesouro in tesouros:
            if tesouros == "lindas mulheres":
                print("Você encontrou Sereias. Sua tripulação foi salva, pois você possui Lindas Mulheres a bordo.")
            else:
                quantidade_piratas/=2
                print(f"Você encontrou Sereias, que massacre! Metade da tripulação ({quantidade_piratas}) virou comida de Sereia!")
