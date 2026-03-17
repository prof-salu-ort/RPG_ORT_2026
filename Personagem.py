class Personagem:
    def __init__(self, nome, forca, ataque, defesa, vida):
        self.__nome = nome
        self.__forca = forca
        self.__ataque = ataque
        self.__defesa = defesa
        self.__vida = vida

    @property
    def nome(self):
        return self.__nome

    @property
    def forca(self):
        return self.__forca

    @property
    def ataque(self):
        return self.__ataque

    @property
    def defesa(self):
        return self.__defesa

    @property
    def vida(self):
        return self.__vida

    @nome.setter
    def nome(self, nome):
        self.__nome = nome

    def atacar(self):
        return int(self.__forca * self.__ataque)

    def defender(self):
        return int((self.__forca * self.__defesa ) / 2)

    def receber_dano(self, dano):
        if dano < 0:
            print('Valor invalido')
            return
        if self.__vida - dano < 0:
            self.__vida = 0
        else:
            self.__vida -= dano

    def curar(self, cura):
        if cura < 0:
            print('Valor invalido')
            return
        if self.__vida + cura > 100:
            self.__vida = 100
        else:
            self.__vida += cura

