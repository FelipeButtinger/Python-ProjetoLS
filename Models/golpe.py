# region Class Golpe
class Golpe:
    # region Constructor
    def __init__(self, nome, danoBase, chanceAcerto, usosTotais):
        self.nome = nome
        self.danoBase = danoBase
        self.chanceAcerto = chanceAcerto
        self.usosTotais = usosTotais
        self.usos = usosTotais
    # endregion Constructor

    # region Getters
    def get_nome(self):
        return self.nome

    def get_danoBase(self):
        return self.danoBase

    def get_chanceAcerto(self):
        return self.chanceAcerto

    def get_usosTotais(self):
        return self.usosTotais

    def get_usos(self):
        return self.usos
    # endregion Getters

    # region Setters
    def set_nome(self, nome):
        self.nome = nome

    def set_danoBase(self, danoBase):
        self.danoBase = danoBase

    def set_chanceAcerto(self, chanceAcerto):
        self.chanceAcerto = chanceAcerto

    def set_usosTotais(self, usosTotais):
        self.usosTotais = usosTotais

    def set_usos(self, usos):
        self.usos = usos
    # endregion Setters

    def usar(self):
        self.usos -1
# endregion Class Golpe
