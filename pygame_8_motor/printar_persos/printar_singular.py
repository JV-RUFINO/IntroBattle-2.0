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


# ESSENCIAIS
from codigo_compartilhado    import Estado 

# PERSONAGENS
from criar_personagens       import Personagem

# PYGAME
from pygame                  import Surface     as Superficie 

# IMPORTAÇÕES GERAIS

from dataclasses             import dataclass


'=== CÓGIGO REAL ==='


@dataclass
class Printar_Singular:
    personagem       : Personagem              # EX      : Paladino() , Esqueleto()
    escala           : tuple                   # Ex      : ( 100 , 125 )
    eventos_gravados : list[ list[int , int] ] # Exemplo : [ [ pygame.K_UP , 1 ] , [ pygame.K_DOWN , 2 ] ]

    @property
    def posicao( _ ):
        return _.personagem.coordenadas        # ( int , int ) / EX: ( 125 , 786 )

    @posicao.setter
    def posicao( _ , nova_coordenada : tuple ):
        _.personagem.coordenadas = nova_coordenada

    def retornar_gravado( _ , evento : int ) -> int | bool:
        for ev , numero in _.eventos_gravados:
            if evento == ev:
                return numero
        return False

    def print_singular( _ , screen : Superficie ):
        # PRINTANDO O ALVO
        _.personagem.mostrar_animacao( screen , _.escala )
        # PRINTANDO O ALVO

    def __call__( _ , screen : Superficie ):
        _.print_singular( screen )


'=== TESTES ==='


if __name__ == "__main__":
    import pygame
    from pygame                 import QUIT             as SAIR_X , Clock
    from codigo_compartilhado   import Imagem_Opcoes    as IOp
    from pygame                 import K_UP             as CIMA , K_DOWN as BAIXO
    from pygame.image           import load             as carregar_imagem

    """def teste(
        screen :Superficie, 
            info_extra : ... = None,
                index = None,
                    eventos:list = None):
        '''for event in eventos:
            if event.type == SAIR_X: # pygame.QUIT
                return False'''

        BP : Printar_Seleção_Perso    = info_extra[0]
        aliados                       = info_extra[1]
        'inimigos                    = info_extra[1][1]'
        
        '''BP(screen,
            aliados,
            *inimigos)'''

        BP(screen,   # screen -> Surface 
            aliados, # aliados -> dict
            0,       # index_selecionado -> int
            [])      # aliados_escolhidos -> list

        return True"""

    pygame.init()

    screen = pygame.display.set_mode((1280, 720))
    clock  = Clock()

    # CÓDIGO PARA TESTAR

    imagem = IOp(carregar_imagem('banco_dados/Cenarios/cena_battle.png'))


    BP = Printar_Singular( None , None , [[BAIXO, 1],[CIMA,2]] )
    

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


'=== TESTES ==='


if __name__ == "__main__":
    ...