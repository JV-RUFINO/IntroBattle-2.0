def ADC_caminhos_simples() -> list:
    from sys        import path     as caminho
    from pathlib    import Path     as Caminhozão

    arquivo = str( Caminhozão(__file__).resolve().parents[1] )
    try:
        for numero_inutil in range(len(caminho)):
            caminho.remove( arquivo )
    except ValueError:
        caminho.append( arquivo )

    return caminho


ADC_caminhos_simples()


try:
    from Ataque         import Ataque
    from Carga          import Carga
    from Defesa         import Defesa
    from Velocidade     import Velocidade
    from Vida           import Vida
except ModuleNotFoundError:
    from .Ataque        import Ataque
    from .Carga         import Carga
    from .Defesa        import Defesa
    from .Velocidade    import Velocidade
    from .Vida          import Vida

if __name__ == "__main__":
    ...