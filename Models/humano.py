from Models.entidade import Entidade

# region Class Humano
class Humano(Entidade):
    # region Constructor
    def __init__(self, nome, vida, nivel, dinheiro, classe, arma, armadura, magias):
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
# endregion Class Humano
