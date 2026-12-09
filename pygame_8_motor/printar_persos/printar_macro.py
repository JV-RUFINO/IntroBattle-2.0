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
from codigo_compartilhado   import Estado 

# PERSONAGENS
from criar_personagens      import Personagem

# PYGAME
from pygame                 import Surface              as Superficie 

# IMPORTAÇÕES GERAIS

try:
    from printar_singular       import Printar_Singular
    from printar_conjunto       import Printar_Conjunto
except ModuleNotFoundError:
    from .printar_singular       import Printar_Singular
    from .printar_conjunto       import Printar_Conjunto


'=== CÓGIGO REAL ==='


class Printar_Macro:
    def __init__( _ , *conjuntos : Printar_Conjunto ):
        try:
            _.macro_estoque = tuple(*conjuntos) #  
        except TypeError:
            _.macro_estoque = tuple(conjuntos)  # 

        _.index = 0

    def retornar_geral( _ , info ) -> list:
        original = _.posicao_generica
        lista    = []

        for n in range(_.conjunto_atual.quantidade_conjunto):
            _.posicao_generica = n

            lista.append( info() )

        _.posicao_generica = original

        return lista
    
    @property
    def conjunto_atual( _ ) -> Printar_Conjunto:
        return _.macro_estoque[_.index]
    
    @property
    def posicao_generica( _ ):
        return _.conjunto_atual.selecionado

    @posicao_generica.setter
    def posicao_generica( _ , novo ):
        _.conjunto_atual.selecionado = novo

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

    def __call__( _ , screen : Superficie ):
        _.printar_todos( screen )


'=== TESTES ==='


if __name__ == "__main__":
    import pygame
    from pygame                 import QUIT as SAIR_X , Clock
    from codigo_compartilhado   import Imagem_Opcoes as IOp
    from pygame.image           import load                 as carregar_imagem
    from pygame                 import K_UP                 as CIMA , K_DOWN as BAIXO

    pygame.init()

    screen = pygame.display.set_mode((1280, 720))
    clock  = Clock()

    # CÓDIGO PARA TESTAR

    imagem = IOp(carregar_imagem('banco_dados/Cenarios/cena_battle.png'))


    BP = Printar_Macro( Printar_Conjunto( Printar_Singular( None , None , [[BAIXO, 1],[CIMA,2]] ) ) )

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


        print(BP.singulares)

        # RENDER YOUR GAME HERE

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()