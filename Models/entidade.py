# region Class Entidade
class Entidade:
    # region Constructor
    def __init__(self, nome, vida, mana):
        self.nome = nome
        self.vida = vida
        self.mana = mana
    # endregion Constructor

    # region Getters
    def get_nome(self):
        return self.nome

    def get_vida(self):
        return self.vida
    
    def get_mana(self):
        return self.mana
    # endregion Getters

    # region Setters
    def set_nome(self, nome):
        self.nome = nome

    def set_vida(self, vida):
        self.vida = vida

    def set_mana(self, mana):
        self.mana = mana
    # endregion Setters

    def receber_dano(self, dano_recebido):
        self.vida = self.vida-dano_recebido

    def recuperar_mana_basico(self):
        return 0
# endregion Class Entidade
