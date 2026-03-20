#pedir gastos e separar por categoria 
def pedir_gastos():
    gastos=[]

    while True: 
        nome = input ("nome do gasto(ou 'sair'):")

        if nome.lower ()== 'sair':
            break

        categoria = input ("categoria (alimentação,lazer,transporte...):")

    while True:
        try:
            valor = float(input("Valor: "))
            break
        except ValueError:
            print("⚠️ Digite um número válido.")

        essencial= input ("é essencial? (s/n):").lower()

        gastos.append({"nome":nome,"categoria":categoria,'valor':valor,'essencial':essencial})
    
    return gastos

#recomendar as melhorias para o cliente 
def recomendar_melhorias(renda ,gastos):
    total= sum(g['valor'] for g in gastos)

    print ("\n📈ÁNALISE FINANCEIRA\n")

#gastos nao essenciais
    nao_essenciais=[g for g in gastos if g["essencial"]== 'n']

    if nao_essenciais: 
        print ('Voce pode reduzir gastos em:')
        for g in nao_essenciais:
            print (f"- {g['nome']} (R${g['valor']:.2f})")

#ver se esta gastando demais em lazer
    total_lazer = sum(g['valor'] for g in gastos if g['categoria']=="lazer")

    if total_lazer > renda *0.2:
        print ('\n⚠️ Voce esta gastando mais que 20% em lazer')
        print ('considere reduzir esse valor')

#se estiver sobrando dinheiro 
    sobra= renda - total

    if sobra>0:
        print (f'\n💰 Voce pode investir R${sobra:.2f} por mes.')
        print ("considere investir em renda fixa ou reserva de emergencia")
    
    else:
        print ("\n❌ seus gastos estao maiores que sua renda.")
        
renda = float(input("Digite sua renda mensal: "))

gastos = pedir_gastos()

recomendar_melhorias(renda, gastos)