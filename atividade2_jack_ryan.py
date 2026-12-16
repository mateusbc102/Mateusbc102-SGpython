print ("Bem vindo a operação Varredura de Frequências... Forneça as informações abaixo...")
abortar = False
codigo_de_sinal = []
while abortar == False:
    pergunta_analista = input("Qual o nome do analista de plantão?: ")
    if pergunta_analista.lower() == "abortar":
        print ("Missão abortada...")
        abortar = True
    else:
        pergunta_quantidade = int(input("Quantos sinais serão captados em cada rodada de escuta? "))
        for indice in range(pergunta_quantidade):
            sinal = input("Que mensagem você conseguiu captar? ")
            if sinal.lower() == "abortar":
                print("Missão abortada...")
                abortar = True
                break    
            elif sinal == "":
                print("Sinal vazio")
            elif len(sinal) < 3:
                print("Ruído")
            else:
                print("Sinal válido.")
                codigo_de_sinal.append(sinal)
        print(f"O analista {pergunta_analista} queria interceptar {pergunta_quantidade}\ne apenas {len(codigo_de_sinal)} foram válidos: {codigo_de_sinal}")
        codigo_de_sinal.clear()
print("a Missão foi abortada, abandonar posto")
