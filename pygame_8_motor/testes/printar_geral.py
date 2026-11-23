from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# ESSENCIAIS
from codigo_compartilhado    import Estado , Perso

# CÓDIGO COPIADO
from codigo_compartilhado    import Linkzin

# PERSONAGENS
from criar_personagens       import Personagem

# PYGAME
from pygame                  import Surface  as Superficie 
from pygame.event            import Event
from pygame                  import K_UP     as CIMA , K_DOWN as BAIXO
from pygame.transform        import scale    as imagem_escala
from pygame.image            import load     as carregar_imagem

# IMPORTAÇÕES GERAIS


from printar    import Printar_Singular
from printar_conjunto import Printar_Conjunto


'=== CÓGIGO REAL ==='


# IMPORTAÇÕES GERAIS

from dataclasses import dataclass
from abc         import ABC


'=== CÓGIGO REAL ==='


class Printar_Geral:
    def __init__( _ , *conjuntos : Printar_Conjunto ):
        try:
            _.macro_estoque = tuple(*conjuntos) #  
        except TypeError:
            _.macro_estoque = tuple(conjuntos)  # 

        _.index = 0

    def retornar_geral( _ , info ) -> list:
        original = _.conjunto_atual.selecionado
        lista    = []
        for n in range(_.conjunto_atual.quantidade_conjunto):
            _.conjunto_atual.selecionado = n

            lista.append( info() )

        _.conjunto_atual.selecionado = original

        return lista
    @property
    def conjunto_atual( _ ) -> Printar_Conjunto:
        return _.macro_estoque[_.index]

    @property
    def singular_atual( _ ) -> Printar_Singular:
        return _.conjunto_atual.conteudo_selecionado()

    @property
    def singulares( _ ) -> list[Printar_Singular]:
        return _.retornar_geral( _.conjunto_atual.conteudo_selecionado )

    @property
    def persos( _ ) -> list[Personagem]:
        return _.retornar_geral( _.conjunto_atual.perso_selecionado )

    @property
    def evs( _ ) -> list[ list[ int , int ] ]:
        return _.retornar_geral( _.conjunto_atual.evs_selecionados )
    
    @property
    def estados( _ ) -> list[Estado]:
        return _.conjunto_atual.todos_estados

    def retornar_evs( _ , evento : int ):
        return [ conjunto.retornar_gravados( evento ) for conjunto in _.macro_estoque ]

    def printar_solo( _ , screen : Superficie ):
        _.conjunto_atual.printar_singular( screen )

    def printar( _ , screen : Superficie ):
        _.conjunto_atual.printar_conjunto( screen )

    def printar_todos( _ , screen : Superficie ):
        original = _.index
        for numero in range( len(_.macro_estoque) ):
            _.index = numero

            _.printar( screen )

        _.index = original


'=== TESTES ==='


if __name__ == "__main__":
    from pygame import QUIT as SAIR_X , Clock
    import pygame
    from codigo_compartilhado import Imagem_Opcoes as IOp

    pygame.init()

    screen = pygame.display.set_mode((1280, 720))
    clock  = Clock()

    # CÓDIGO PARA TESTAR

    imagem = IOp(carregar_imagem('banco_dados/Cenarios/cena_battle.png'))


    BP = Printar_Geral( Printar_Conjunto( Printar_Singular( None , None , [[BAIXO, 1],[CIMA,2]] ) ) )

    # Example file showing a basic pygame "game loop"
    running = True
    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        eventos = pygame.event.get()
        
        for event in eventos:
            if event.type == pygame.QUIT:
                running = False

                break

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("purple")


        print(BP)

        # RENDER YOUR GAME HERE

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()