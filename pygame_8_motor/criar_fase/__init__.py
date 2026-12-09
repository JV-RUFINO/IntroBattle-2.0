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
    from micro_cenas            import Micro_Cena , Cena_Fundida      
    from rolo_cenas             import Rolo_Cenas
    from rodar_cenas            import Rodar_Cenas
    from ambiente_interativo    import Ambiente_Interativo , Criar_Fase
    from macro_ambiente         import Macro_ambiente
except ModuleNotFoundError:
    from .micro_cenas           import Micro_Cena       
    from .rolo_cenas            import Rolo_Cenas
    from .rodar_cenas           import Rodar_Cenas
    from .ambiente_interativo   import Ambiente_Interativo , Criar_Fase 
    from .macro_ambiente        import Macro_ambiente