# region Class Magia
class Magia:
    # region Constructor
    def __init__(self, nome, dano, mana, tipo, chanceAcerto, raridade, descricao):
        self.nome = nome
        self.dano = dano
        self.mana = mana
        self.tipo = tipo
        self.chanceAcerto = chanceAcerto
        self.raridade = raridade
        self.descricao = descricao
    # endregion Constructor

    # region Getters
    def get_nome(self):
        return self.nome

    def get_dano(self):
        return self.dano

    def get_mana(self):
        return self.mana

    def get_tipo(self):
        return self.tipo

    def get_chanceAcerto(self):
        return self.chanceAcerto

    def get_raridade(self):
        return self.raridade

    def get_descricao(self):
        return self.descricao
    # endregion Getters

    # region Setters
    def set_nome(self, nome):
        self.nome = nome

    def set_dano(self, dano):
        self.dano = dano

    def set_mana(self, mana):
        self.mana = mana

    def set_tipo(self, tipo):
        self.tipo = tipo

    def set_chanceAcerto(self, chanceAcerto):
        self.chanceAcerto = chanceAcerto

    def set_raridade(self, raridade):
        self.raridade = raridade

    def set_descricao(self, descricao):
        self.descricao = descricao
    # endregion Setters
# endregion Class Magia
