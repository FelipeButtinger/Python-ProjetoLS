# region Class Armadura
class Armadura:
    # region Constructor
    def __init__(self, nome, dano, defesa, categoria, descricao):
        self.nome = nome
        self.dano = dano
        self.defesa = defesa
        self.categoria = categoria
        self.descricao = descricao
    # endregion Constructor

    # region Getters
    def get_nome(self):
        return self.nome

    def get_dano(self):
        return self.dano

    def get_defesa(self):
        return self.defesa

    def get_categoria(self):
        return self.categoria
    
    def get_descricao(self):
        return self.descricao

    def get_info(self):
        return (
            f"Nome: {self.nome}\n"
            f"Dano: {self.dano}\n"
            f"Defesa: {self.defesa}\n"
            f"Descrição: {self.descricao}"
        )
    # endregion Getters

    # region Setters
    def set_nome(self, nome):
        self.nome = nome

    def set_dano(self, dano):
        self.dano = dano

    def set_defesa(self, defesa):
        self.defesa = defesa

    def set_categoria(self, categoria):
        self.categoria = categoria

    def set_descricao(self, descricao):
        self.descricao = descricao
    # endregion Setters

    
# endregion Class Armadura
