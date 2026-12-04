from desafios.d029.classes029 import Diario
from rich import print


def main():
    meudiario = Diario()
    meudiario.escrever("Estou Escrevendo python")
    meudiario.senha('CeV!')

    try:
        meudiario.ler('CeV!')
    except Exception as e:
        print(f"ERRO: {e}")



if __name__ == '__main__':
    main()