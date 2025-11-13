# region Class Entidade
class Entidade:
    # region Constructor
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
    # endregion Constructor

    # region Getters
    def get_nome(self):
        return self.nome

    def get_vida(self):
        return self.vida
    # endregion Getters

    # region Setters
    def set_nome(self, nome):
        self.nome = nome

    def set_vida(self, vida):
        self.vida = vida
    # endregion Setters
# endregion Class Entidade
