def ADC_caminhos_simples() -> list:
    from sys        import path     as caminho
    from pathlib    import Path     as Caminhozão

    arquivo = str( Caminhozão(__file__).resolve().parents[1] )
    try:
        for temporario in caminho:
            caminho.remove( arquivo )
    except ValueError:
        caminho.append( arquivo )

    return caminho


ADC_caminhos_simples()


try:
    from dimensoes              import Dimensoes
    from botao                  import Botao
    from conjunto_botoes        import Conjunto_Botoes
    from criar_selecoes         import Seleção_Horizontal , Seleção_Vertical
except ModuleNotFoundError:
    from .dimensoes             import Dimensoes
    from .botao                 import Botao
    from .conjunto_botoes       import Conjunto_Botoes
    from .criar_selecoes        import Seleção_Horizontal , Seleção_Vertical