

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
from box_exterior       import Stat

# ABSTRATOS
try:
    from stat_dlc       import Stat_DLC
except ModuleNotFoundError:
    from .stat_dlc      import Stat_DLC


'=== CÓDIGO REAL ==='


class Ataque(Stat_DLC):
    def __init__( _ , numero: int ):
        super().__init__( numero , 'ATAQUE' )

    @staticmethod
    def TIPO() -> Stat:
        return Stat.ATAQUE

    @property
    def niveis_status( _ ) -> list:
        return super().niveis_status

    @property
    def mostrar_imagem( _ ):
        return super().mostrar_imagem
    
    def resetar_status(_):
        return super().resetar_status()


'=== TESTES ==='


if __name__ == "__main__":
    # Example file showing a basic pygame "game loop"
    import pygame
    from motor_exterior import Linkzin

    from pygame import image
    from os import getcwd

    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))

    pygame.display.set_caption("IntroBattle")

    clock = pygame.time.Clock()
    running = True


    A = Ataque(2)

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYUP:
                print(":/")
                if event.key == pygame.K_RIGHT:
                    A.numero += 1

                elif event.key == pygame.K_LEFT:
                    A.numero -= 1

                elif event.key == pygame.K_SPACE:
                    A.resetar_status()

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("purple")
        # RENDER YOUR GAME HERE

        'screen.blit(A.mostrar_imagem(),(100,100))'
        A.mostrar_imagem( screen , (100,100))

        print(A)

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()