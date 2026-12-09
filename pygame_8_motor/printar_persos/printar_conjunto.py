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
from pygame                  import Surface             as Superficie 

# IMPORTAÇÕES GERAIS
try:
    from printar_singular        import Printar_Singular
except ModuleNotFoundError:
    from .printar_singular      import Printar_Singular


'=== CÓGIGO REAL ==='


class Printar_Conjunto:
    def __init__( _ , *singulares : Printar_Singular ):
        try:
            _.estoque = tuple(*singulares) # [ Printar_Singular(personagem=..., escala=..., eventos_gravados=...) , ... ]
        except TypeError:
            _.estoque = tuple(singulares)  # [ Printar_Singular(personagem=..., escala=..., eventos_gravados=...), Printar_Singular(personagem=..., escala=..., eventos_gravados=...), ... ]

        _.__selecionado = 0

    @property
    def quantidade_conjunto( _ ) -> int:
        return len(_.estoque)

    @property
    def selecionado( _ ) -> int:
        return _.__selecionado
    
    @selecionado.setter
    def selecionado( _ , novo ):
        if type( novo ) == int:
            if novo < 0:
                novo = _.quantidade_conjunto - 1
            if novo >= _.quantidade_conjunto:
                novo = 0
        else:
            novo = [ type(n) for n in _.estoque ].index( ( type(novo) ) )

        _.__selecionado = novo

    def conteudo_selecionado( _ ) -> Printar_Singular:
        return _.estoque[_.selecionado]

    def perso_selecionado( _ ) -> Personagem:
        return _.conteudo_selecionado().personagem

    def evs_selecionados( _ ) -> list[ list[ int , int ] ]:
        return _.conteudo_selecionado().eventos_gravados

    @property
    def posicao( _ ) -> tuple[ int , int ] :
        return _.conteudo_selecionado().posicao

    @posicao.setter
    def posicao( _ , coordenadas : tuple ):
        _.conteudo_selecionado().posicao = coordenadas

    @property
    def todos_estados( _ ) -> list[Estado]:
        return [ singular.personagem.estado_atual for singular in _.estoque]

    def retornar_gravados( _ , evento : int ) -> list[int]:
        return [ singular.retornar_gravado( evento ) for singular in _.estoque ]

    def resetar( _ ):
        _.selecionado = 0 

    def printar_singular( _ , screen : Superficie ):
        _.conteudo_selecionado().print_singular( screen )

    def printar_conjunto( _ , screen : Superficie ):
        original = _.selecionado
        for numero in range( _.quantidade_conjunto ):
            _.selecionado = numero

            _.printar_singular( screen )

        _.selecionado = original

    def __len__( _ ):
        return _.quantidade_conjunto

    def __repr__( _ ) -> str:
        return f'{type(_).__name__}( estoque = {_.estoque} )'


'=== TESTES ==='


if __name__ == "__main__":
    from pygame import QUIT as SAIR_X , Clock
    import pygame
    from codigo_compartilhado import Imagem_Opcoes as IOp
    from pygame                  import K_UP        as CIMA , K_DOWN as BAIXO
    from pygame.image            import load        as carregar_imagem

    pygame.init()

    screen = pygame.display.set_mode((1280, 720))
    clock  = Clock()

    # CÓDIGO PARA TESTAR

    imagem = IOp(carregar_imagem('banco_dados/Cenarios/cena_battle.png'))


    BP = Printar_Conjunto( Printar_Singular(None , None , [[BAIXO, 1],[CIMA,2]]), Printar_Singular(None , None , [[CIMA, 1],[BAIXO,2]]) )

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