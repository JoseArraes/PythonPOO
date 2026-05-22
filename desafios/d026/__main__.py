from rich import print, inspect

from funcionarios import *


def main():
    f1 = FuncionarioMensalista("José Santos", 8500)
    f2 = FuncionarioHorista("João José", 25, 250)
    f1.calcular_salario()
    f1.analisar_salario()
    f2.calcular_salario()
    f2.analisar_salario()
    #inspect(f1)

if __name__=="__main__":
    main()