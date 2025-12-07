# region Class Magia
class Magia:
    # region Constructor
    def __init__(self, nome, dano, mana, chanceAcerto, descricao):
        self.nome = nome
        self.dano = dano
        self.mana = mana
        self.chanceAcerto = chanceAcerto
        self.descricao = descricao
    # endregion Constructor

    # region Getters
    def get_nome(self):
        return self.nome

    def get_dano(self):
        return self.dano

    def get_mana(self):
        return self.mana

    def get_chanceAcerto(self):
        return self.chanceAcerto

    def get_descricao(self):
        return self.descricao
    
    def get_info(self):
        return(
            f"Nome: {self.nome}\n"
            f"Dano: {self.dano}\n"
            f"Mana necessária: {self.mana}\n"
            f"Chance de acerto: {self.chanceAcerto}\n"
            f"Descrição: {self.descricao}"
        )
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

    def set_descricao(self, descricao):
        self.descricao = descricao
    # endregion Setters
# endregion Class Magia
