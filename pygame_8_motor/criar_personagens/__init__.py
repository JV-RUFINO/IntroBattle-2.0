from __future__ import annotations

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
    from personagem     import Personagem
    from magias         import Magias
    from status         import Status
except ModuleNotFoundError:
    from .personagem     import Personagem
    from .magias         import Magias
    from .status         import Status
