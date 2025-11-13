from Models.entidade import Entidade

# region Class Humano
class Humano(Entidade):
    # region Constructor
    def __init__(self, nome, vida, mana, nivel, dinheiro, classe, arma, armadura, magias):
        super().__init__(nome, vida)
        self.nivel = nivel
        self.dinheiro = dinheiro
        self.classe = classe
        self.arma = arma
        self.armadura = armadura
        self.magias = list(magias) if magias is not None else []
    # endregion Constructor

    # region Getters
    def get_nivel(self):
        return self.nivel

    def get_dinheiro(self):
        return self.dinheiro

    def get_classe(self):
        return self.classe

    def get_arma(self):
        return self.arma

    def get_armadura(self):
        return self.armadura

    def get_magias(self):
        return self.magias
    # endregion Getters

    # region Setters
    def set_nivel(self, nivel):
        self.nivel = nivel

    def set_dinheiro(self, dinheiro):
        self.dinheiro = dinheiro

    def set_classe(self, classe):
        self.classe = classe

    def set_arma(self, arma):
        self.arma = arma

    def set_armadura(self, armadura):
        self.armadura = armadura

    def set_magias(self, magias):
        self.magias = list(magias) if magias is not None else []
    # endregion Setters

    def receber_dano(self, dano_recebido):
        defesa = 0

        # defesa da armadura (se existir)
        if self.armadura is not None:
            defesa += self.armadura.get_defesa()

        # defesa da arma (se existir)
        if self.arma is not None:
            defesa += self.arma.get_defesa()

        # dano totalmente mitigado
        if defesa >= dano_recebido:
            return "Sua defesa bloqueou todo o dano!"

        # dano real recebido
        dano_final = dano_recebido - defesa
        self.vida = self.vida - dano_final

        # evita vida negativa
        if self.vida < 0:
            self.vida = 0

        return f"Dano recebido: {dano_final}. Vida atual: {self.vida}"

    def receber_classe(self, classe):
        self.classe = classe
        self.vida = classe.get_vidaMaxima()
        self.mana = classe.get_manaMaxima()
# endregion Class Humano
