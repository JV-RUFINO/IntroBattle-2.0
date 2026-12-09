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

# PRINTAR
try:
    from printar_macro    import Printar_Singular , Printar_Conjunto , Printar_Macro
except ModuleNotFoundError:
    from .printar_macro    import Printar_Singular , Printar_Conjunto , Printar_Macro

# PERSONAGENS
from criar_personagens    import Personagem

# GERAL
from codigo_compartilhado import Estado


'=== CÓGIGO REAL ==='


class Printar_Geral(Printar_Macro):
    def __init__( _ , *conjunto_persos: tuple[ tuple[Personagem] , tuple[Personagem] ] , 
                            tamanhos : tuple[tuple[int,int]] , posicoes : tuple[tuple[int,int]] ,
                                    evs_gravados : list[list[ int , int ] , list[ int , int ]]):
        
        r = _.retornar_conjuntos( conjunto_persos , tamanhos , evs_gravados )
        
        super().__init__( r )

        _.definir_posicoes( posicoes )
                
        _.fase_escolha = False

    def retornar_conjuntos( _ , conjunto_persos: tuple[ tuple[Personagem] , tuple[Personagem] ] ,
                                    tamanhos : tuple[tuple[int,int]] ,
                                            evs_gravados : list[list[ int , int ] , list[ int , int ]]):
        resultado = []
        for index_conjunto in range(len(conjunto_persos)):
            tam , evs = tamanhos[index_conjunto] , evs_gravados[index_conjunto]

            resultado.append( 
                    Printar_Conjunto( [ Printar_Singular( index_single , tam , evs )
                                    for index_single in conjunto_persos[index_conjunto] ] ))

        return tuple(resultado)

    def definir_posicoes( _ , posicoes : tuple[tuple[int,int]] ):
        selecionado = 0
        for numero in range( len(_.macro_estoque) ):
            _.index = numero
            for sin in _.singulares:
                sin : Printar_Singular

                sin.posicao = posicoes[_.index][selecionado]

                selecionado += 1

            selecionado = 0 

        _.index = 0
    
    def mudar_selecionado( _ , evento : int ):
        resultado   = _.retornar_evs( evento )[_.index][_.posicao_generica]

        if type( resultado ) != False:
            _.posicao_generica -= resultado
            
            if _.posicao_generica >= len(_.conjunto_atual):
                _.posicao_generica = 0
            elif _.posicao_generica < 0:
                _.posicao_generica = len(_.conjunto_atual) - 1  

        return resultado

    def alterar_estados( _ , conjunto_estados : list[Estado] ):
        for numero in range(len(_.persos)):
            _.persos[numero].estado_atual = conjunto_estados[numero]

        return conjunto_estados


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


    'BP = Printar_Geral( Printar_Conjunto( Printar_Singular( None , None , [[BAIXO, 1],[CIMA,2]] ) ) )'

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


        'print(BP.singulares)'

        # RENDER YOUR GAME HERE

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()