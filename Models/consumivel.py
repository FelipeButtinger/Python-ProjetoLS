# region Class Consumivel
class Consumivel:
    # region Constructor
    def __init__(self, nome, cura, descricao):
        self.nome = nome
        self.cura = cura
        self.descricao = descricao
    # endregion Constructor

    # region Getters
    def get_nome(self):
        return self.nome

    def get_cura(self):
        return self.cura
    
    def get_descricao(self):
        return self.descricao
    
    def get_info(self):
        return(
            f"Nome: {self.nome}\n"
            f"Descrição: {self.descricao}\n"
            f"Cura: {self.cura}"
        )
    # endregion Getters

    # region Setters
    def set_nome(self, nome):
        self.nome = nome

    def set_cura(self, cura):
        self.cura = cura

    def set_descricao(self, descricao):
        self.descricao = descricao

    # endregion Setters


# endregion Class Consumivel
