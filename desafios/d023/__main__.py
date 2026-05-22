from rich import print, inspect
from poligono import *

def main():
    q = Quadrado(12)

    print(f"Um [green]quadrado[/] de lado {q.lado}cm tem Perímetro de [blue]{q.perimetro()}cm[/]")
    print(f"Um [green]quadrado[/] de lado {q.lado}cm tem Area de [blue]{q.area():.1f}cm²[/]")
    #inspect(p1, methods=True)

    c = Circulo(12)
    print(f"\nUm [green]circulo[/] de raio {c.raio}cm tem perimetro de [blue]{c.perimetro():.2f}cm[/]")
    print(f"Um [green]circulo[/] de raio {c.raio}cm tem area de [blue]{c.area():.2f}cm²[/]")

if __name__ == "__main__":
    main()