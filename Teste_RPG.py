from Personagem import Personagem

juca = Personagem('Juca', 10, 5, 4, 100)
helen = Personagem('Helen', 8, 6, 5, 100)
print(f'Personagem: {juca.nome}')
print(f'Personagem: {helen.nome}')
print()
print(f'{juca.nome} ataca {helen.nome}.')
juca_dano = juca.atacar()
print(f'{juca.nome} aplicou um ataque de {juca_dano} de dano.')
helen_defesa = helen.defender()
print(f'{helen.nome} absorve {helen_defesa} pontos do dano.')
dano_sofrido_helen = juca_dano - helen_defesa
print(f'{helen.nome} sofreu um dano de {dano_sofrido_helen} pontos.')
helen.receber_dano(dano_sofrido_helen)
print(f'{helen.nome} possui {helen.vida} pontos de vida.')