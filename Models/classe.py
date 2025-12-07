# region Class Classe
class Classe:
    # region Constructor
    def __init__(self, nome, forca, vidaMaxima, manaMaxima, inteligencia, categoriasArmas, categoriasArmaduras):
        self.nome = nome
        self.forca = forca
        self.vidaMaxima = vidaMaxima
        self.manaMaxima = manaMaxima
        self.inteligencia = inteligencia
        self.categoriasArmas = categoriasArmas
        self.categoriasArmaduras = categoriasArmaduras
    # endregion Constructor

    # region Getters
    def get_nome(self):
        return self.nome

    def get_forca(self):
        return self.forca

    def get_vidaMaxima(self):
        return self.vidaMaxima

    def get_manaMaxima(self):
        return self.manaMaxima

    def get_inteligencia(self):
        return self.inteligencia

    def get_categoriasArmas(self):
        return self.categoriasArmas

    def get_categoriasArmaduras(self):
        return self.categoriasArmaduras
    
    def get_info(self):
        return (
            f"Classe: {self.nome}\n"
            f"Força: {self.forca}\n"
            f"Vida: {self.vidaMaxima}\n"
            f"Mana: {self.manaMaxima}\n"
            f"Inteligência: {self.inteligencia}"
        )
    # endregion Getters

    # region Setters
    def set_nome(self, nome):
        self.nome = nome

    def set_forca(self, forca):
        self.forca = forca

    def set_vidaMaxima(self, vidaMaxima):
        self.vidaMaxima = vidaMaxima

    def set_manaMaxima(self, manaMaxima):
        self
