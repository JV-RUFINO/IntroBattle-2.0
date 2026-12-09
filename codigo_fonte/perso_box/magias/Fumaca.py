'''def ADC_caminhos( *excluir_dirs , foco_dir : tuple[str] = "" , incluir_pycache = False ) -> list:
    'excluir_dirs    = os diretorios que contenham um desses nomes serão excluidos na lista'
    'foco_dir        = é o diretorio que vai ser usado de referência'
    'incluir_pycache = define se o __pycache__ será excluido ou não da lista'
    from pathlib import Path as Caminhozão
    from sys     import path as caminho
    from os.path import join as juntar_caminhos

    # VERSÃO ORIGINAL : caminho.append(str(Caminhozão(__file__).resolve().parents[1]))
    # ALT: [c.resolve() for c in Caminhozão().glob(path.join("**")) if c.is_dir() and '__pycache__' not in str(c)]
    for caminhozinho in Caminhozão( foco_dir ).glob( juntar_caminhos("**") ):
        str_caminhozinho = str(caminhozinho)

        if str_caminhozinho in caminho:
            continue

        elif caminhozinho.is_file():
            continue

        elif incluir_pycache == False and '__pycache__' in str_caminhozinho:
            continue

        elif any([ nome_dir in str_caminhozinho for nome_dir in excluir_dirs ]):
            continue

        caminho.append( str_caminhozinho )

    return caminho

if __name__ == "__main__":
    from pathlib import Path as Caminhozão
    A = Caminhozão(__file__)
    a = ADC_caminhos( foco_dir= str( A.parents[2].name ))'''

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


# ABSTRATOS
from box_exterior         import Magias

# ESSÊNCIAIS
from box_exterior         import Magi , Stat
from box_exterior         import Linkzin
from box_exterior         import Projetil

# STATUS
from status               import Velocidade 
from status               import Ataque

# IMPORTAÇÕES GERAIS
from os                   import listdir


'=== CÓDIGO REAL ==='


class Fumaça(Magias):
    def __init__(_):
        super().__init__()

        _.nome        = "FUMAÇA"

        _.caminho     = Linkzin( _.caminho , 'FUMAÇA' , 'VFX 2 Separated frames' )
        _.todos_nomes = listdir( Linkzin( _.caminho ) )

    @staticmethod
    def TIPO() -> Magi:
        Magi.Fumaça

    @staticmethod
    def dano_magia( STATUS ):
        return int(STATUS[Stat.CARGA])

    @staticmethod
    def aplicar_efeitos( autor , alvo ):
        autor + Velocidade(2)
        autor + Ataque(1)

        return None

    @property
    def dano(_) -> int:
        return super().dano

    @dano.setter
    def definir_dano(_, novo: int):
        _.dano = novo

    @property
    def coordenadas_imagem(_) -> set:
        return None

    def mostrar_animacao(_, coordenadas: tuple) -> Projetil:
        return Projetil(coordenadas,[ _.imagem( Linkzin( _.caminho , nome ) ) for nome in _.todos_nomes ])


'=== TESTES ==='


if __name__ == "__main__":
    # Example file showing a basic pygame "game loop"
    import pygame
    from pygame.event   import get as capturar_evento
    from pygame.time    import Clock as Relogio
    from pygame.display import set_mode as definir_janela , set_caption as definir_titulo

    # pygame setup
    pygame.init()
    F = Fumaça()
    F_anim = F.mostrar_animacao(((100,100),(100,200)))

    screen = definir_janela((1280, 720))
    definir_titulo("IntroBattle")


    clock = Relogio()
    running = True

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in capturar_evento():
            if event.type == pygame.QUIT:
                running = False

            
        # fill the screen with a color to wipe away anything from last frame
        screen.fill("purple")
        # RENDER YOUR GAME HERE

        if F_anim.running == False:
            F_anim.running = True
        
        F_anim(screen)
        

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()

    