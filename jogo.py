import os
import time
import random

from Models.consumivel import Consumivel
from Models.humano import Humano
from Models.magia import Magia
from Models.monstro import Monstro
from Models.golpe import Golpe
from Models.arma import Arma
from Models.armadura import Armadura
from Models.classe import Classe

def Limpar():
    time.sleep(2.5)
    print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")

#region Preparação
lista_classes = []
#region Classes
Classe1 = Classe(nome="Mago",
                 forca=4,
                 vidaMaxima=130,
                 manaMaxima=130,
                 inteligencia=7,
                 categoriasArmas=[1],
                 categoriasArmaduras=[1])
lista_classes.append(Classe1)

Classe2 = Classe(nome="Ladino",
                 forca=6,
                 vidaMaxima=150,
                 manaMaxima=90,
                 inteligencia=4,
                 categoriasArmas=[2],
                 categoriasArmaduras=[2])
lista_classes.append(Classe2)

Classe3 = Classe(nome="Guerreiro",
                 forca=11,
                 vidaMaxima=170,
                 manaMaxima=70,
                 inteligencia=3,
                 categoriasArmas=[2,3],
                 categoriasArmaduras=[2,3])
lista_classes.append(Classe3)

Classe4 = Classe(nome="Druida",
                 forca=8,
                 vidaMaxima=160,
                 manaMaxima=110,
                 inteligencia=6,
                 categoriasArmas=[1,5,3],
                 categoriasArmaduras=[1,3])
lista_classes.append(Classe4)

Classe5 = Classe(nome="Tanque",
                 forca=9,
                 vidaMaxima=240,
                 manaMaxima=60,
                 inteligencia=2,
                 categoriasArmas=[3,4],
                 categoriasArmaduras=[3,4])
lista_classes.append(Classe5)
#endregion

lista_armas = []
#region Armas
Arma1 = Arma("Varinha", 5, 1, 0.20, 1, "Varinha básica amplificadora de magia.")
lista_armas.append(Arma1)

Arma2 = Arma("Adaga leve", 6, 1, 0.25, 2, "Perfeita para ataques rápidos.")
lista_armas.append(Arma2)

Arma3 = Arma("Espada curta", 9, 2, 0.12, 3, "Espada equilibrada e confiável.")
lista_armas.append(Arma3)

Arma4 = Arma("Alabarda robusta", 11, 1, 0.07, 4, "Pesada, porém letal.")
lista_armas.append(Arma4)

Arma5 = Arma("Manoplas rúnicas", 7, 3, 0.08, 5, "As runas brilham com magia interna.")
lista_armas.append(Arma5)

Arma6 = Arma("Tomo da proteção", 1, 5, 0.6, 1, "Um tomo mágico imbuído com magia de proteção")
lista_armas.append(Arma6)

Arma7 = Arma("Estilingue", 7, 0, 0.15, 2, "Estilingue que atira esferas de metal")
lista_armas.append(Arma7)
#endregion armas

lista_armaduras = []
#region Armaduras
Armadura1 = Armadura("Manto Arcano", 3, 5, 1, "Manto leve com proteção mágica.")
lista_armaduras.append(Armadura1)

Armadura2 = Armadura("Couro endurecido", 1, 7, 2, "Pele tratada oferecendo mobilidade e defesa.")
lista_armaduras.append(Armadura2)

Armadura3 = Armadura("Malha reforçada", 2, 8, 3, "Boa defesa sem perda total de mobilidade.")
lista_armaduras.append(Armadura3)

Armadura4 = Armadura("Placas médias", -2, 10, 4, "Muito protetora, porém pesada.")
lista_armaduras.append(Armadura4)

Armadura5 = Armadura("Gambeson espiritual", 5, 5, 5, "Tecidos místicos que amplificam magia.")
lista_armaduras.append(Armadura5)

Armadura6 = Armadura("Capa mágica", 1, 7, 1, "Capa com runas de proteção")
lista_armaduras.append(Armadura6)

Armadura7 = Armadura("sobretudo leve", 4, 4, 2, "Sobretudo leve que facilita mobilidade e ataque.")
lista_armaduras.append(Armadura7)
#endregion

#region Magias
Magia1  = Magia("Bola de Fogo",       22, 17, 0.68, "Uma esfera flamejante explosiva.")
Magia2  = Magia("Raio Arcano",        17, 13, 0.82, "Feixe preciso de energia arcana.")
Magia3  = Magia("Seta Sombria",       14, 10, 0.88, "Projétil sombrio de rápida execução.")
Magia4  = Magia("Lança de Gelo",      25, 20, 0.60, "Gelo afiado que perfura o alvo.")
Magia5  = Magia("Explosão Arcana",    30, 25, 0.45, "Explosão instável de energia pura.")
Magia6  = Magia("Chama Fantasma",     12,  8, 0.95, "Fogo etéreo extremamente preciso.")
Magia7  = Magia("Punho Etéreo",       18, 15, 0.72, "Impacto mágico de curto alcance.")
Magia8  = Magia("Flecha Elétrica",    20, 14, 0.78, "Descarga elétrica veloz.")
Magia9  = Magia("Impacto Terreno",    28, 22, 0.55, "Golpe energético que treme o chão.")
Magia10 = Magia("Orbe Místico",       16, 12, 0.85, "Orbe que segue lentamente o alvo.")
Magia11 = Magia("Vinha Espreitante",  21, 15, 0.70, "Raízes atacam de surpresa.")
Magia12 = Magia("Rajada Lunar",       17, 11, 0.84, "Energia suave porém precisa.")
Magia13 = Magia("Explosão Selvagem",  27, 21, 0.50, "Força bruta da natureza.")
Magia14 = Magia("Golpe Retumbante",   23, 18, 0.60, "O som da pancada ecoa no ar.")
Magia15 = Magia("Grito de Guerra",    15, 10, 0.90, "Ataque sonoro certeiro.")
Magia16 = Magia("Colisão Brutal",     32, 26, 0.40, "Investida brutal e arriscada.")
Magia17 = Magia("Murro de Pedra",     18, 12, 0.75, "Golpe físico com reforço mágico.")

#Esse dicionário distribui as magias por classe.
#A existência dele facilita para não precisar armazenar as magias nas classes e sim no Humano.
magias_por_classe = {
    "Mago": [
        Magia1,  
        Magia2,  
        Magia5,        
        Magia10, 
    ],

    "Ladino": [
        Magia3,  
        Magia7, 
        Magia8, 
    ],

    "Guerreiro": [
        Magia14, 
        Magia15, 
        Magia16, 
    ],

    "Druida": [
        Magia11, 
        Magia12, 
        Magia13, 
        Magia6,  
    ],

    "Tanque": [
        Magia9,   
        Magia14, 
        Magia17,  
    ]
}
#endregion

#region Golpes
# Haffe
Golpe_Haffe_1 = Golpe("Corte Rápido", 18, 0.90, 8)
Golpe_Haffe_2 = Golpe("Estocada Precisa", 21, 0.83, 5)
Golpe_Haffe_3 = Golpe("Corte Profundo", 25, 0.75, 3)

# OverCrawl
Golpe_OverCrawl_1 = Golpe("Garras Cortantes", 20, 0.80, 5)
Golpe_OverCrawl_2 = Golpe("Investida Aérea", 26, 0.68, 3)

# Campbell
Golpe_Campbell_1 = Golpe("Martelada Brutal", 24, 0.78, 5)
Golpe_Campbell_2 = Golpe("Colisão Violenta", 21, 0.72, 4)
Golpe_Campbell_3 = Golpe("Jogo de Corpo", 17, 0.70, 4)
#endregion

lista_monstros = []
#region monstros
Monstro1 = Monstro("Haffe", 3, 160, 70, "Esqueleto", 6,
                   [Golpe_Haffe_1, Golpe_Haffe_2, Golpe_Haffe_3],
                   [Magia("Seta Sombria", 15, 10, 0.80, "")])
lista_monstros.append(Monstro1)

Monstro2 = Monstro("OverCrawl", 1, 210, 40, "Wyvern", 10,
                   [Golpe_OverCrawl_1, Golpe_OverCrawl_2],
                   [Magia("Bola de Fogo", 23, 17, 0.68, "")])
lista_monstros.append(Monstro2)

Monstro3 = Monstro("Campbell", 4, 230, 80, "Minotauro", 9,
                   [Golpe_Campbell_1, Golpe_Campbell_2, Golpe_Campbell_3],
                   [Magia("Impacto Terreno", 26, 22, 0.55, "")])
lista_monstros.append(Monstro3)
#endregion

#region consumíveis
pagina = Consumivel("Página de pergaminho", 30, "A página de um pergaminho de cura antigo que foi perdido")
pocao = Consumivel("Poção de cura", 45, "Poção de cura básica, criada a partir do sangue de monstros alados")
rampage = Consumivel("Rampage", 75, "Droga sintética criada a partir da medula óssea de um dragão")
#endregion consumíveis

#region seleção de classe
def Listar_Classes():
    for i,classe in enumerate(lista_classes):
        print("------------------------------")
        print(f"ID: {i+1}")
        print(classe.get_info())

def Escolher_Classe():
    Limpar()
    print("-----Lista de classes-----")
    Listar_Classes()
    while True:
        try:
            escolha = int(input("\nEscolha uma classe pelo id: "))

            if 1 <= escolha <= len(lista_classes):
                Jogador.receber_classe(lista_classes[escolha - 1])
                print("\nClasse selecionada com sucesso!")
                print(Jogador.get_info())
                break
            else:
                print("ID inválido. Tente novamente.\n")

        except ValueError:
            print("Digite apenas números!\n")
#endregion

#region seleção de arma inicial
def Filtrar_Armas():
    armasFiltradas = []

    categoriasPermitidas = Jogador.get_classe().get_categoriasArmas()
    for arma in lista_armas:
        if arma.get_categoria() in categoriasPermitidas:
            armasFiltradas.append(arma)

    
    return armasFiltradas

def Listar_Armas(armasFiltradas):
    for i, arma in enumerate(armasFiltradas):
        print("------------------------------")
        print(f"ID: {i+1}")
        print(arma.get_info())

def Escolher_Arma():
    Limpar()
    print("-----Armas disponíveis para sua classe-----")
    armasFiltradas = Filtrar_Armas()

    Listar_Armas(armasFiltradas)

    while True:
        try:
            escolha = int(input("\nAgora escolha uma arma pelo ID: "))

            if 1 <= escolha <= len(armasFiltradas):
                Jogador.set_arma(armasFiltradas[escolha - 1])
                print("\nArma selecionada com sucesso!")
                print(Jogador.get_arma().get_info())
                break
            else:
                print("ID inválido. Tente novamente.\n")

        except ValueError:
            print("Digite apenas números!\n")
#endregion

#region seleção de armadura inicial
def Filtrar_Armaduras():
    armadurasFiltradas = []

    categoriasPermitidas = Jogador.get_classe().get_categoriasArmaduras()

    for armadura in lista_armaduras:
        if armadura.get_categoria() in categoriasPermitidas:
            armadurasFiltradas.append(armadura)

    return armadurasFiltradas

def Listar_Armaduras(armadurasFiltradas):
    for i, armadura in enumerate(armadurasFiltradas):
        print("------------------------------")
        print(f"ID: {i+1}")
        print(armadura.get_info())

def Escolher_Armadura():
    Limpar()
    print("-----Armaduras disponíveis para sua classe-----")
    armadurasFiltradas = Filtrar_Armaduras()
    
    Listar_Armaduras(armadurasFiltradas)

    while True:
        try:
            escolha = int(input("\nAgora escolha uma armadura pelo ID: "))

            if 1 <= escolha <= len(armadurasFiltradas):
                Jogador.set_armadura(armadurasFiltradas[escolha - 1])
                print("\nArmadura selecionada com sucesso!")
                print(Jogador.get_armadura().get_info())
                break
            else:
                print("ID inválido. Tente novamente.\n")

        except ValueError:
            print("Digite apenas números!\n")
#endregion

def Distribuir_Magias():
    Limpar()
    classe_nome = Jogador.get_classe().get_nome()

    magiasDisponiveis = magias_por_classe.get(classe_nome, [])

    print("\n----- Magias recebidas pela sua classe -----")
    
    for magia in magiasDisponiveis:
        Jogador.receber_magia(magia)
        print(f"Magia recebida: {magia.get_nome()}")

    Limpar()

nomeJogador = input("Insira o nome do jogador\n")

Jogador = Humano(nome = nomeJogador,vida=100, mana=100, consumiveis=[pagina,pocao,rampage])

Escolher_Classe()

Escolher_Arma()

Escolher_Armadura()

Distribuir_Magias()
#endregion Preparação

Limpar()
print(Jogador.get_full_info())

#region Ações jogador
#region Consumível
def Listar_Consumiveis():
    consumiveis = Jogador.get_consumiveis()
    print("\n-- Itens de Cura --")

    for i, c in enumerate(consumiveis):
        print(f"{i+1} - {c.get_info()}")

    print("0 - Voltar")

def Usar_Consumivel():
    while True:
        consumiveis = Jogador.get_consumiveis()

        if len(consumiveis) == 0:
            print("\n---Você não possui consumíveis.---")
            return False
        
        Listar_Consumiveis()

        try:
            escolha = int(input("\nSelecione um item: "))

            if escolha == 0:
                return False

            if 1 <= escolha <= len(consumiveis):
                item = consumiveis[escolha - 1]

                # Aplicar cura
                cura = item.get_cura()
                vida_max = Jogador.classe.get_vidaMaxima()

                Jogador.vida += cura
                if Jogador.vida > vida_max:
                    Jogador.vida = vida_max

                # Remove consumível para não poder usar de novo
                consumiveis.pop(escolha - 1)

                print(f"\n---Você usou {item.get_nome()} e recuperou {cura} de vida!---")
                #recupera mana por não usar magia
                Jogador.recuperar_mana_basico()
                return True

            print("ID inválido.")

        except ValueError:
            print("Digite apenas números.")
#endregion Consumível

def Ataque_Basico(monstro):
    # Recupera mana por não usar magia
    Jogador.recuperar_mana_basico()

    # Calcular o dano com força da classe + dano da arma + dano da armadura
    dano = (
        Jogador.classe.get_forca()
        + Jogador.get_arma().get_dano()
        + Jogador.get_armadura().get_dano()
    )

    # Testa se será crítico
    chance_crit = Jogador.get_arma().get_chanceCritico()
    chance_crit += Jogador.classe.get_inteligencia() * 0.02  # Aumenta a chance do crítico pra cada ponto de inteligência da classe

    critico = False
    if random.random() < chance_crit:
        critico = True
        dano *= 2

    # Aplica o dano
    monstro.receber_dano(dano)

    if critico:
        print(f"\n---CRÍTICO! Você causou {dano} de dano!---")
    else:
        print(f"\n---Você causou {dano} de dano!---")

    print("--- Você recuperou 20 de mana! ---")
    return True

def Escolher_Magia(monstro):
    while True:
        magias = Jogador.get_magias()

        print("\n-- Lista de Magias --")
        for i, magia in enumerate(magias):
            print(f"{i+1} - {magia.get_info()}")
            print("\n--------------------------")
        print("0 - Voltar")

        try:
            escolha = int(input("\nEscolha uma magia: "))

            if escolha == 0:
                return False

            if 1 <= escolha <= len(magias):
                magia = magias[escolha - 1]

                #captura dados de mana para verificar
                mana_atual = Jogador.get_mana()
                mana_necessaria = magia.get_mana()

                # vValida se o jogador tem mana suficiente para usar a magia.
                if mana_atual < mana_necessaria:
                    print("\n* Mana insuficiente! *")
                    continue

                # A inteligência da classe aumenta a chance de acerto da magia
                chance_acerto = (magia.get_chanceAcerto()) + (Jogador.classe.get_inteligencia() * 0.02)
                if random.random() > chance_acerto:
                    Jogador.set_mana(mana_atual - mana_necessaria)
                    print("\n*** A magia errou o alvo! ***")
                    return True

                # dano base
                dano = magia.get_dano()

                # bônus da arma (se categoria 1 ou 5)
                arma = Jogador.get_arma()
                if arma and arma.get_categoria() in [1, 5]:
                    dano += arma.get_dano()

                # bônus da armadura (se categoria 1 ou 5)
                armadura = Jogador.get_armadura()
                if armadura and armadura.get_categoria() in [1, 5]:
                    dano += armadura.get_dano()

                # aplicar dano ao monstro
                monstro.receber_dano(dano)

                # consumir mana
                Jogador.set_mana(mana_atual - mana_necessaria)

                print(f"\nVocê usou {magia.get_nome()} causando {dano} de dano!")
                return True

            print("ID inválido.")

        except ValueError:
            print("Digite apenas números.")
#endregion Ações jogador

#region Ações Monstro
def Turno_Monstro(monstro):
    print(f"\n---Turno de {monstro.get_nome()}!")

    tentativas = 0

    while tentativas < 10:  # Impede que o monstro fique infinitamente pensando no que fazer
        tentativas += 1
        
        escolha = random.randint(0, 1)  # 0 = golpe, 1 = magia

        #fluxo ao tentar usar golpe
        if escolha == 0:
            golpes = monstro.get_golpes()

            golpes_disponiveis = [g for g in golpes if g.get_usos() > 0]

            if len(golpes_disponiveis) == 0:
                continue

            golpe = random.choice(golpes_disponiveis)

            # chance de acerto (inteligência aumenta)
            chance = golpe.get_chanceAcerto() + (monstro.get_inteligencia() * 0.02)

            print(f"{monstro.get_nome()} tentou usar o golpe {golpe.get_nome()}!")

            if random.random() <= chance:
                dano = golpe.get_danoBase()

                defendido = Jogador.receber_dano(dano)
                golpe.usar()  # reduz uso do golpe
                if defendido>dano:
                    print(f"O golpe acertou! Mas você defendeu todo o dano!")
                else:
                    print(f"O golpe acertou! Você recebeu {dano-defendido} de dano!")
            else:
                golpe.usar()
                print("O golpe errou!")

            return

        #Fluxo aotentar usar magia
        if escolha == 1:
            magias = monstro.get_magias()

            magias_disponiveis = [m for m in magias if m.get_mana() <= monstro.get_mana()]

            if len(magias_disponiveis) == 0:
                continue

            magia = random.choice(magias_disponiveis)

            print(f"{monstro.get_nome()} lançou {magia.get_nome()}!")

            # chance de acerto
            chance = magia.get_chanceAcerto() + (monstro.get_inteligencia() * 0.02)

            # descontar mana
            monstro.set_mana(monstro.get_mana() - magia.get_mana())

            if random.random() <= chance:
                dano = magia.get_dano()
                defendido = Jogador.receber_dano(dano)
                if defendido>dano:
                    print(f"A magia acertou! Mas você defendeu todo o dano!")
                else:
                    print(f"A magia acertou! Você recebeu {dano-defendido} de dano!")
                
            else:
                print("A magia errou!")

            return

    # Se chegou aqui, não conseguiu fazer nada → PASSA O TURNO
    print(f"{monstro.get_nome()} não conseguiu agir e passou o turno.")
    monstro.set_mana(monstro.get_mana() + 15)
    print("🔵 O monstro recuperou 15 de mana.")
#endregion Ações Monstro

#region Batalha
def Gerar_Sequencia_Monstros():
    # cria uma cópia da lista de monstros aleatória e sem repetir
    sequencia = lista_monstros.copy()
    random.shuffle(sequencia)

    return sequencia[:3]

def Menu_Agir(monstro):
    while True:
        print(
            f"\n-- Escolha o que fazer --\n"
            f"1 - Ver informações\n"
            f"2 - Ataque básico\n"
            f"3 - Magias\n"
            f"4 - Consumíveis\n"
            f"5 - Ver inimigo\n"
            f"6 - Desistir\n"
        )

        try:
            escolha = int(input("Ação: "))

            match escolha:
                case 1:
                    print("\n-- Suas informações --")
                    print(Jogador.get_full_info())
                case 2:
                    if Ataque_Basico(monstro):
                        return
                case 3:
                    if Escolher_Magia(monstro):
                        return
                case 4:
                    if Usar_Consumivel():
                        return
                case 5:
                    print(monstro.get_info())
                case 6:
                    print("\nVocê desistiu.")
                    exit()
        except ValueError:
            print("Digite apenas números.")

def Batalha(monstro):
    print(f"\nUm {monstro.get_nome()} apareceu!")

    while Jogador.get_vida() > 0 and monstro.get_vida() > 0:

        
        print(f"Vida do monstro: {monstro.get_vida()}\n")
        print(Jogador.get_full_info())

        print("1 - Ataque básico")
        print("2 - Usar magia")
        print("3 - Usar consumível")
        print("4 - Desistir")

        acao = input("Escolha sua ação: ")

        if acao == "1":
            Ataque_Basico(monstro)

        elif acao == "2":
            Escolher_Magia(monstro)

        elif acao == "3":
            usou = Usar_Consumivel()
            if not usou:
                continue
        elif acao == "4":
            exit()
        else:
            print("Opção inválida.")
            continue

        if monstro.get_vida() > 0:
            Turno_Monstro(monstro)

    if Jogador.get_vida() <= 0:
        print("\n💀 Você morreu...")
        return False
    
    print(f"\n🏆 Você derrotou {monstro.get_nome()}!\n")
    return True

def Iniciar_Campanha():
    Limpar()
    print("\nVocê iniciará uma campanha de 3 batalhas!\n")

    sequencia = Gerar_Sequencia_Monstros()

    for i, monstro in enumerate(sequencia):

        print(f"\n=== BATALHA {i+1}/3 ===")

        venceu = Batalha(monstro)
        if not venceu:
            print("\n☠ Fim da campanha.")
            return

    print("\n🎉 PARABÉNS! Você venceu as 3 batalhas e completou a campanha!")

Iniciar_Campanha()
#endregion Batalha






