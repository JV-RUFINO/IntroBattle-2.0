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
    from fluxo_jogo import Fluxo_Jogo
except ModuleNotFoundError:
    from .fluxo_jogo import Fluxo_Jogo