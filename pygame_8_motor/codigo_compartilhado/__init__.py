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
    # funcoes compartilhadas
    from simples.acao_classe        import acao_classe
    from simples.filtrar_classe     import filtrar_classe
    from simples.repetidor          import repetidor_de_func
    from simples.linkzin            import Linkzin
    from simples.spritesheet        import porcao_imagens, imagem_unica , carregar_tira
    from simples.adc_caminhos       import ADC_caminhos

    # classes compartilhadas
    from complexo.cor_opcoes        import Cor_Opcoes
    from complexo.opcoes_gerais     import Opcoes_Geral
    from complexo.imagem_opcoes     import Imagem_Opcoes
    from complexo.projetil          import Projetil
    from complexo.caixa_texto       import Caixa_Texto , texto_decorador
    
    # enumeradores
    from enumeradores               import Condicao , Magi , Stat, Perso , Estado , Combate
except ModuleNotFoundError:
    # funcoes compartilhadas
    from .simples.acao_classe       import acao_classe
    from .simples.filtrar_classe    import filtrar_classe
    from .simples.repetidor         import repetidor_de_func
    from .simples.linkzin           import Linkzin
    from .simples.spritesheet       import porcao_imagens, imagem_unica , carregar_tira
    from .simples.adc_caminhos      import ADC_caminhos

    # classes compartilhadas
    from .complexo.cor_opcoes       import Cor_Opcoes
    from .complexo.opcoes_gerais    import Opcoes_Geral
    from .complexo.imagem_opcoes    import Imagem_Opcoes
    from .complexo.projetil         import Projetil
    from .complexo.caixa_texto      import Caixa_Texto , texto_decorador

    # enumeradores
    from .enumeradores              import Condicao , Magi , Stat, Perso , Estado , Combate
