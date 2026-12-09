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

# CODIGO COMPARTILHADO  
from box_exterior               import Projetil
from box_exterior               import Linkzin
from box_exterior               import Cor_Opcoes        , Imagem_Opcoes
from box_exterior               import Caixa_Texto       , texto_decorador
from box_exterior               import repetidor_de_func , acao_classe      , filtrar_classe
from box_exterior               import carregar_tira     , porcao_imagens   , imagem_unica

# ETIQUETAS
from box_exterior               import Combate           , Condicao         , Estado 
from box_exterior               import Magi              , Perso            , Stat

# STATUS
from box_exterior               import Status
from status                     import Vida
from status                     import Ataque
from status                     import Velocidade
from status                     import Defesa
from status                     import Carga

# MAGIAS
from magias.BolaDeFogo          import BolaDeFogo
from magias.Ventania            import Ventania
from magias.Fumaca              import Fumaça
from magias.JadoDAgua           import JatoDAgua

# LAYERS_ASBSTRATO
from abstratos.aliado           import Aliado 
from abstratos.inimigo          import Inimigo

# PERSONAGENS
from box_exterior   import Personagem , Magias , Status

if __name__ == "__main__":
    ...