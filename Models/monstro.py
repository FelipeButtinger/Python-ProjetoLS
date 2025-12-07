from Models.entidade import Entidade

# region Class Monstro
class Monstro(Entidade):
    # region Constructor
    def __init__(self, nome, inteligencia, vida, mana, especie, dano, golpes, magias):
        super().__init__(nome, vida, mana)
        # espera-se que golpes seja um iterável de Golpe (lista)
        mana_maxima = mana
        self.inteligencia = inteligencia
        self.especie = especie
        self.dano = dano
        # converter para lista para garantir comportamento de coleção
        self.golpes = list(golpes) if golpes is not None else []
        # converter para lista para garantir comportamento de coleção
        self.magias = list(magias) if magias is not None else []
    # endregion Constructor

    # region Getters
    def get_inteligencia(self):
        return self.inteligencia

    def get_especie(self):
        return self.especie

    def get_dano(self):
        return self.dano

    def get_golpes(self):
        return self.golpes

    def get_magias(self):
        return self.magias
    
    def get_info(self):
        return(
            f"{self.nome} o {self.especie}\n"
            f"Vida: {self.vida}"
        )
    # endregion Getters

    # region Setters
    def set_inteligencia(self, inteligencia):
        self.inteligencia = inteligencia

    def set_especie(self, especie):
        self.especie = especie

    def set_dano(self, dano):
        self.dano = dano

    def set_golpes(self, golpes):
        self.golpes = list(golpes) if golpes is not None else []

    def set_magias(self, magias):
        self.magias = list(magias) if magias is not None else []
    # endregion Setters

    def receber_dano(self, danoRecebido):
        self.vida -= danoRecebido
        if self.vida < 0:
            self.vida = 0
        return self.vida
    
    def recuperar_mana_basico(self):
        #recuperação de mana ao não usar magias
        mana_max = self.classe.get_manaMaxima()
        self.mana += 15
        if self.mana > mana_max:
            self.mana = mana_max
# endregion Class Monstro
