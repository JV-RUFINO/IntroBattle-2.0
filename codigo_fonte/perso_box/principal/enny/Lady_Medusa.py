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


# ESSÊNCIAIS
from perso_exterior         import Linkzin
from perso_exterior         import Caixa_Texto , texto_decorador

# INIMIGOS
from perso_exterior         import Inimigo

# PYGAME
from pygame                 import Color    as Cor
from pygame.image           import load     as carregar_imagem

# IMPORTAÇÕES GERAIS
from os                     import getcwd
from json                   import load     as carregar_json


'== CÓDIGO REAL =='


class Lady_Medusa(Inimigo):
    def __init__( _ , coordenadas: tuple[int, int] = [0, 0]):
        super().__init__( 'Lady Medusa' , "B" , coordenadas )

        with open(Linkzin( getcwd() , 'roteiro' , 'dialogos_perso.json') , 'r' , encoding="utf-8" ) as status:
            _.todas_falas = carregar_json(status)[1]["B"]

    @staticmethod
    def cor_assinatura() -> Cor:
        return Cor( 135 , 135 , 135 )

    @texto_decorador(carregar_imagem(Linkzin( getcwd() , 'banco_dados' , 'Personagens' , 'inimigos' , 'Lady Medusa' , 'idle.png')),Cor(135, 135, 135))
    def falar( _ , frase: str, cor: tuple):
        return frase , cor

    def julgamento_final( _ , dificuldade : int ) -> Caixa_Texto:
        cor = [ Cor( 180 , 0 , 0 ), Cor( 180 , 180 , 0 ) , Cor( 0 , 180 , 0 ) ][dificuldade]

        return _.falar( _.todas_falas[dificuldade] , cor )
        
    def __repr__( _ ):
        return super().repr_inimigo( "A" , "tirana narcisista" , "A chefona foi destronada" )


'== TESTES =='


if __name__ == "__main__":
    # Example file showing a basic pygame "game loop"
    import pygame
    from pygame.event   import get as capturar_evento
    from pygame.time    import Clock as Relogio
    from pygame.display import set_mode as definir_janela , set_caption as definir_titulo
    from motor_exterior import Estado
    
    # pygame setup
    pygame.init()
    C = Lady_Medusa()
    CC: Caixa_Texto = C.falar('aaaaaaaaaaaaaa',Cor(100,100,100))
    C.estado_atual = Estado.Selecionada
    print(C)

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

            '''if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    CC.alt[2] = True
                    
                if event.key == pygame.K_LEFT:
                    CC.alt[1] = True
                
                if event.key == pygame.K_RETURN:
                    CC.alt[0] = True

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    CC.index += 1
                    
                if event.key == pygame.K_LEFT:
                    CC.index -= 1
    
                if event.key == pygame.K_RETURN:
                    CC.rodando = False
                    
                CC.resetar_cores()'''

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    C.coordenadas[0] += 10
                    
                    
                if event.key == pygame.K_LEFT:
                    C.coordenadas[0] -= 10
            
        # fill the screen with a color to wipe away anything from last frame
        screen.fill("purple")

        # RENDER YOUR GAME HERE
        
        C.mostrar_animacao(screen,(200,300))
        
        # RENDER YOUR GAME HERE

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()
    
    

    



