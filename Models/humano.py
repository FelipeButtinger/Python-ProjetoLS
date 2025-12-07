from Models.entidade import Entidade

# region Class Humano
class Humano(Entidade):
    # region Constructor
    def __init__(self, nome, vida, mana, consumiveis):
        super().__init__(nome, vida, mana)
        self.consumiveis = consumiveis

        self.classe = None
        self.arma = None
        self.armadura = None
        self.magias = []
    # endregion Constructor

    # region Getters
    def get_classe(self):
        return self.classe

    def get_arma(self):
        return self.arma

    def get_armadura(self):
        return self.armadura

    def get_magias(self):
        return self.magias
    
    def get_consumiveis(self):
        return self.consumiveis

    def get_info(self):
        return (
            f"Nome: {self.nome}\n"
            f"Vida: {self.vida}\n"
            f"Mana: {self.mana}\n"
            f"Nível: {self.nivel}\n"
            f"Dinheiro: {self.dinheiro}"
        )
    
    def get_full_info(self):
        vidaAtual = str(self.vida) + "/" + str(self.classe.get_vidaMaxima())
        manaAtual = str(self.mana) + "/" + str(self.classe.get_manaMaxima())
        ataque_total = self.classe.get_forca() + self.armadura.get_dano() + self.arma.get_dano()
        defesa_total = self.armadura.get_defesa() + self.arma.get_defesa()

        return(
            f"Nome: {self.nome}\n"
            f"Vida: {vidaAtual}\n"
            f"Mana: {manaAtual}\n"
            f"Ataque total: {ataque_total}\n"
            f"Defesa total: {defesa_total}\n"
            f"---------------------------\n"
            f"Arma:\n {self.arma.get_info()}\n"
            f"---------------------------\n"
            f"Armadura:\n {self.armadura.get_info()}\n"
        )
        
    # endregion Getters

    # region Setters
    def set_classe(self, classe):
        self.classe = classe

    def set_arma(self, arma):
        self.arma = arma

    def set_armadura(self, armadura):
        self.armadura = armadura

    def set_magias(self, magias):
        self.magias = list(magias) if magias is not None else []
    
    def set_consumiveis(self,consumiveis):
        self.consumiveis = list(consumiveis) if consumiveis is not None else []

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
            return defesa

        # dano real recebido
        dano_final = dano_recebido - defesa
        self.vida = self.vida - dano_final

        # evita vida negativa
        if self.vida < 0:
            self.vida = 0

        return defesa

    def receber_classe(self, classe):
        self.classe = classe
        self.vida = classe.get_vidaMaxima()
        self.mana = classe.get_manaMaxima()

    def receber_magia(self, nova_magia):
        self.magias.append(nova_magia)

    def recuperar_mana_basico(self):
        #recuperação de mana ao não usar magias
        mana_max = self.classe.get_manaMaxima()
        self.mana += 20
        if self.mana > mana_max:
            self.mana = mana_max
# endregion Class Humano
