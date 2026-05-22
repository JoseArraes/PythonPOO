from abc import ABC, abstractmethod

class BebidaQuente(ABC):

    def preparar(self):
        print("--- Iniciando o Preparo ---")
        self.ferver_aguar()
        self.misturar()
        self.servir()
        print("--- Bebida Pronta ---\n")

    def ferver_aguar(self):
        print("1. Fervendo água a 100 graus Celsius.")

    @abstractmethod
    def misturar(self):
        pass

    @abstractmethod
    def servir(self):
        pass


class Cafe(BebidaQuente):

    def misturar(self):
        print("2. Passando agua pressurizada pelo pó de café moido")

    def servir(self):
        print("3. Servindo em xícara pequena")


class Cha(BebidaQuente):

    def misturar(self):
        print("2. Mergulhando o sachê de ervas na água.")

    def servir(self):
        print("3. Servindo na caneca de porcelana com limão")


class Leite(BebidaQuente):

    def misturar(self):
        print("2. Passando água pressurizada pelo bico do leite.")

    def servir(self):
        print("3. Servindo Leite na caneca")