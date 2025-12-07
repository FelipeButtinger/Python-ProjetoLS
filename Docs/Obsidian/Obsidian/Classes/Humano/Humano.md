Classe filho de [[Entidade]]

![[Pasted image 20251207083420.png]]

Tem 3 ações possíveis em jogo

1 - Ataque básico
- 1.1: O ataque básico captura é composto da força da classe + dano da arma + dano da armadura.

- 1.2: O ataque básico possui chance de crítico, um atributo da arma, porém, a classe possui um atributo chamado inteligência, cada ponto de inteligência aumenta em 0,02 a chance de acerto crítico.

- 1.3: O crítico duplica o dano.

- 1.4: Usar o ataque básico restaura a mana por não estar usando magia.

---

2 - Listar magias e escolher uma

- 2.1 O jogador ao listar magias pode escolher 0 e retornar ao menu de ações.

- 2.2: Para usar uma magia, ele deve ter mana suficiente, ou seja, mana igual ou maior à mana necessária para cada magia.

- 2.3: Ao usar uma magia, é calculado se ela acerta com base na chance de acerto definida na classe Magia.

	- 2.3.1: A chance de acerto é aumentada em 0.02 para cada ponto de inteligência da classe.

	- 2.3.2: Errar a magia consome mana de qualquer jeito.

- 2.4: O dano da magia pode ser aumentado pelo dano da arma ou dano da armadura, basta que qualquer uma delas tenham as categorias 1 ou 5. Se for o caso, será somado o dano da arma e/ou dano da armadura no dano final da magia.

---

3 - Listar consumíveis e escolher um

- 3.1: O jogador ao listar consumíveis pode escolher 0 e retornar ao menu de ações.

- 3.2: O jogador recebe sempre 3 consumíveis diferentes e não pode ganhar mais.

- 3.3: Um consumível restaura a vida do jogador em uma quantidade determinada ao instanciar o objeto.

- 3.4: Usar um consumível restaura a mana do jogador por não estar usando magia.

---
Ao receber dano, o jogador recebe esse dano por meio do método de classe receber_dano.
Nele, são capturadas a defesa da armadura e da arma, então são somadas para ver quanto dano de fato será recebido a partir do dano inicial do monstro.