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


if __name__ == "__main__":
    ADC_caminhos_simples()



# IMPORTANDO O JOGO
from codigo_fonte       import Fluxo_Jogo , Linkzin
# IMPORTANDO O JOGO

from pygame             import init     as iniciar_pygame   , quit          as encerrar_pygame
from pygame.display     import set_mode as definir_janela   , set_caption   as definir_titulo , set_icon as definir_icone
from pygame.image       import load

from os                 import getcwd , path


'=== CÓDIGO REAL ==='


def iniciar_jogo( janela_definições : tuple[ int , int ] = (1280, 720) , nome_titulo : str = "IntroBattle" ):
    iniciar_pygame()

    # "IntroBattle"
    definir_titulo( nome_titulo )

    icone = load(Linkzin( "Icone-Introbattle.ico" , act_dir= True ))
    definir_icone( icone )

    # (1280, 720)
    screen = definir_janela( janela_definições )

    fluxo = Fluxo_Jogo(screen)
    fluxo()

    encerrar_pygame()

iniciar_jogo()
