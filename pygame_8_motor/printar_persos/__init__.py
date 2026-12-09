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
    from printar_singular       import Printar_Singular
    from printar_conjunto       import Printar_Conjunto
    from printar_macro          import Printar_Macro
    from printar_geral          import Printar_Geral
except ModuleNotFoundError:
    from .printar_singular      import Printar_Singular
    from .printar_conjunto      import Printar_Conjunto
    from .printar_macro         import Printar_Macro
    from .printar_geral         import Printar_Geral