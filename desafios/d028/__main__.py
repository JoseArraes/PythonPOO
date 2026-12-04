from desafios.d028.classes028 import *


def main():
    t = Termostato()
    try:
        t.temperatura = 10
        print(t.ftemperatura)
    except Exception as e:
        print(f"ERRO: {e}")

    print(f"A temperatura atual é {t.ftemperatura}")

if __name__ == "__main__":
    main()