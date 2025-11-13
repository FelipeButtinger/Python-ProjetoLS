# main.py
# Exemplos de uso das classes Humano, Magia, Monstro, Golpe, Arma, Armadura e Classe
# Supondo que os arquivos: humano.py, magia.py, monstro.py, golpe.py, arma.py, armadura.py, classe.py
# estejam no mesmo diretório.

from Models.humano import Humano
from Models.magia import Magia
from Models.monstro import Monstro
from Models.golpe import Golpe
from Models.arma import Arma
from Models.armadura import Armadura
from Models.classe import Classe

def exemplo_1_construtor_com_magias():
    # criar magias
    fogo = Magia("Fogo Fátuo", 20, 10, "elemental", 0.7, "Comum", "Magia de fogo usada por aprendizes")
    gelo = Magia("Lança de Gelo", 15, 8, "elemental", 0.85, "Comum", "Projétil de gelo")

    classe_padrao = Classe("Aventureiro", 5, 100, 30, 10, [1], [1])
    espada = Arma("Espada curta", 8, 0, 0.1, 1, "Comum", "Espada básica")
    couraça = Armadura("Couraça leve", 0, 5, 1, "Comum", "Armadura leve")
    
    humano = Humano("Aldo", 80, 1, 100, classe_padrao, espada, couraça, [fogo, gelo])

    print("== Exemplo 1: magias passadas no construtor ==")
    for m in humano.get_magias():
        
        print(f"Magia: {m.get_nome()} | Dano: {m.get_dano()} | Descrição: {m.get_descricao()}")
    print()

def exemplo_2_adicionar_magia_via_set():
    fogo = Magia("Fogo Fátuo", 20, 10, "elemental", 0.7, "Comum", "Magia de fogo usada por aprendizes")
    gelo = Magia("Lança de Gelo", 15, 8, "elemental", 0.85, "Comum", "Projétil de gelo")
    cura = Magia("Cura", 0, 12, "suporte", 1.0, "Rara", "Restaura vida")
    
    classe_padrao = Classe("Clérigo", 1, 90, 50, 15, [1], [1])
    humano = Humano("Beatriz", 90, 5, 200, classe_padrao, None, None, [gelo, fogo])

    print("== Exemplo 2: adicionar magia usando setter (substituir lista) ==")
    
    magias_atuais = humano.get_magias()
    magias_atuais.append(cura)                  
    humano.set_magias(magias_atuais)             
    # listar
    for m in humano.get_magias():
        print(f"{humano.get_nome()} tem a magia: {m.get_nome()}")
    print()

def exemplo_3_adicionar_magia_manipulando_lista_direta():

    raio = Magia("Raio", 30, 18, "elemental", 0.6, "Épico", "Raio concentrado")
    classe_padrao = Classe("Mago Errante", 0, 70, 120, 40, [1], [1])
    humano = Humano("Ciro", 70, 7, 300, classe_padrao, None, None, [raio])

    print("== Exemplo 3: manipular lista retornada por get_magias() diretamente ==")

    primeira_magia = humano.get_magias()[0]
    print(f"A primeira magia de {humano.get_nome()} é {primeira_magia.get_nome()} com dano {primeira_magia.get_dano()}")


    magia_extra = Magia("Barreira", 0, 20, "suporte", 1.0, "Raro", "Cria uma barreira defensiva")
    humano.get_magias().append(magia_extra)

    print("Lista atualizada de magias:")
    for idx, m in enumerate(humano.get_magias(), start=1):
        print(f"  {idx}. {m.get_nome()} (mana {m.get_mana()})")
    print()

def exemplo_4_acessar_metodo_de_magia_via_humano():

    fogo = Magia("Bola de Fogo", 40, 30, "elemental", 0.5, "Épico", "Explosão de fogo")
    humano = Humano("Dina", 60, 3, 50, None, None, None, [fogo])

    print("== Exemplo 4: diversas formas de acessar métodos de Magia via Humano ==")

    dano1 = humano.get_magias()[0].get_dano()
    print("Dano (acesso índice):", dano1)


    for m in humano.get_magias():
        print(f"{m.get_nome()} -> chance de acerto: {m.get_chanceAcerto()}")

    # 3) guardar referência e depois chamar
    referencia = humano.get_magias()[0]
    print("Nome via referência:", referencia.get_nome())
    print()

def exemplo_5_monstro_com_multiplos_golpes_e_magias():
    # criar golpes
    fraco = Golpe("Investida", 12, 0.9, 12)
    medio = Golpe("Bote Feroz", 20, 0.7, 9)
    forte = Golpe("Impacto Devastador", 32, 0.5, 8)
    # magias do monstro
    veneno = Magia("Sopro Venenoso", 10, 5, "veneno", 0.6, "Raro", "Envenena o alvo")
    # criar monstro com listas de golpes e magias
    monstro = Monstro("Goblin Rei", 20, 120, "Goblin", 6, [fraco, medio, forte], [veneno])

    print("== Exemplo 5: Monstro com múltiplos golpes e magias ==")
    print(f"Monstro: {monstro.get_nome()} (espécie: {monstro.get_especie()})")
    print("Golpes:")
    for g in monstro.get_golpes():
        print(f" - {g.get_nome()} | Dano base: {g.get_danoBase()} | Usos restantes: {g.get_usos()}")
    print("Magias do monstro:")
    for m in monstro.get_magias():
        print(f" - {m.get_nome()} | Dano: {m.get_dano()} | Chance: {m.get_chanceAcerto()}")
    print()

def exemplo_6_substituir_lista_de_magias_por_nova():
    cura = Magia("Cura Menor", 0, 6, "suporte", 1.0, "Comum", "Restaura um pouco de vida")
    humano = Humano("Eros", 55, 2, 30, None, None, None, [cura])
    print("== Exemplo 6: substituir lista inteira de magias com set_magias() ==")
    print("Antes:", [m.get_nome() for m in humano.get_magias()])
    nova_lista = [Magia("Explosão Arcana", 50, 40, "arcano", 0.4, "Lendário", "Explosão massiva")]
    humano.set_magias(nova_lista)
    print("Depois:", [m.get_nome() for m in humano.get_magias()])
    print()

def exemplo_7_escolher_magia():
    print("== Exemplo 7: escolher magia e mostrar dano ==")

    # Criando algumas magias
    fogo = Magia("Bola de Fogo", 40, 30, "elemental", 0.5, "Épico", "Explosão de fogo")
    gelo = Magia("Lança de Gelo", 22, 15, "elemental", 0.75, "Incomum", "Lança congelante")
    raio = Magia("Raio Concentrado", 55, 40, "elemental", 0.4, "Raro", "Raio elétrico poderoso")

    # Criando humano com essas magias
    humano = Humano("Milo", 80, 4, 120, None, None, None, [fogo, gelo, raio])

    # Listar magias
    print(f"Magias de {humano.get_nome()}:")
    for i, magia in enumerate(humano.get_magias(), start=1):
        print(f"{i} - {magia.get_nome()}")

    # Escolher magia
    try:
        escolha = int(input("\nEscolha uma magia pelo número: "))
        lista = humano.get_magias()

        if escolha < 1 or escolha > len(lista):
            print("Escolha inválida!")
            return

        magia_escolhida = lista[escolha - 1]

        # Mostrar o dano
        print(f"\nVocê escolheu: {magia_escolhida.get_nome()}")
        print(f"Dano dessa magia: {magia_escolhida.get_dano()}\n")

    except ValueError:
        print("Entrada inválida, digite apenas números.")

def exemplo_8_usar_magia_em_monstro():
    print("== Exemplo 8: escolher magia para causar dano em um monstro ==")

    # Criando magias
    fogo = Magia("Bola de Fogo", 40, 30, "elemental", 0.5, "Épico", "Explosão de fogo")
    gelo = Magia("Gelo Cortante", 25, 18, "elemental", 0.7, "Comum", "Gelo afiado")
    cura = Magia("Cura", 0, 10, "suporte", 1.0, "Rara", "Recupera vida")

    # Humano com magias
    humano = Humano("Ragnar", 100, 5, 200, None, None, None, [fogo, gelo, cura])

    # Criando monstro
    golpe_dummy = Golpe("Investida", 10, 0.8, 10)
    monstro = Monstro("Goblin", 5, 80, "Goblin", 4, [golpe_dummy], [])

    print(f"\nMonstro encontrado: {monstro.get_nome()} com {monstro.get_vida()} de vida.\n")

    # Listando magias do humano
    print(f"Magias de {humano.get_nome()}:")
    for i, magia in enumerate(humano.get_magias(), start=1):
        print(f"{i} - {magia.get_nome()} (Dano: {magia.get_dano()})")

    # Escolhendo magia
    try:
        escolha = int(input("\nEscolha uma magia pelo número: "))
        lista_magias = humano.get_magias()

        if escolha < 1 or escolha > len(lista_magias):
            print("Escolha inválida!")
            return

        magia_usada = lista_magias[escolha - 1]
        dano = magia_usada.get_dano()

        print(f"\n{humano.get_nome()} usou {magia_usada.get_nome()} causando {dano} de dano!")

        # Aplicando o dano ao monstro
        vida_atual = monstro.get_vida()
        monstro.set_vida(vida_atual - dano)

        # Vida não pode ficar abaixo de 0 (opcional, mas seguro)
        if monstro.get_vida() < 0:
            monstro.set_vida(0)

        print(f"Vida atual do monstro {monstro.get_nome()}: {monstro.get_vida()}\n")

    except ValueError:
        print("Entrada inválida, digite apenas números.")

def exemplo_9_receber_dano_em_monstro():
        # Criando algumas magias
    fogo = Magia("Bola de Fogo", 40, 30, "elemental", 0.5, "Épico", "Explosão de fogo")
    gelo = Magia("Lança de Gelo", 22, 15, "elemental", 0.75, "Incomum", "Lança congelante")
    raio = Magia("Raio Concentrado", 55, 40, "elemental", 0.4, "Raro", "Raio elétrico poderoso")

    #criando armas
    
    espada = Arma("Espada curta", 8, 3, 0.1, 1, "Comum", "Espada básica")
    couraça = Armadura("Couraça leve", 0, 5, 1, "Comum", "Armadura leve")
    # Criando humano com essas magias
    humano = Humano("Milo", 80, 4, 120, None, espada, couraça, [fogo, gelo, raio])

    manaAtual = humano.get_mana
    # Listando magias do humano
    print(f"Magias de {humano.get_nome()}:")
    for i, magia in enumerate(humano.get_magias(), start=1):
        print(f"{i} - {magia.get_nome()} (Dano: {magia.get_dano()})")

    # Escolhendo magia
    try:
        escolha = int(input("\nEscolha uma magia pelo número: "))
        lista_magias = humano.get_magias()

        if escolha < 1 or escolha > len(lista_magias):
            print("Escolha inválida!")
            return

        magia_usada = lista_magias[escolha - 1]

        mana_atual = humano.get_mana
        mana_magia = 
        dano = magia_usada.get_dano()

        print(f"\n{humano.get_nome()} usou {magia_usada.get_nome()} causando {dano} de dano!")

        # Aplicando o dano ao monstro
        vida_atual = monstro.get_vida()
        monstro.set_vida(vida_atual - dano)

        # Vida não pode ficar abaixo de 0 (opcional, mas seguro)
        if monstro.get_vida() < 0:
            monstro.set_vida(0)

        print(f"Vida atual do monstro {monstro.get_nome()}: {monstro.get_vida()}\n")

    except ValueError:
        print("Entrada inválida, digite apenas números.")
    print(humano.get_vida())
    humano.receber_dano(10)
    print(humano.get_vida())

if __name__ == "__main__":
    exemplo_9_receber_dano_em_monstro()
