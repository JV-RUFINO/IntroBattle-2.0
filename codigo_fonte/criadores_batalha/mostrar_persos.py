from __future__ import annotations

def ADC_caminhos( *excluir_dirs , foco_dir : tuple[str] = "" , incluir_pycache = False ) -> list:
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
    a = ADC_caminhos( foco_dir= str( A.parents[1].name ))


# PRINTAR
from motor_exterior     import Printar_Singular , Printar_Conjunto , Printar_Geral , Printar_Macro

# ESSENCIAIS
from motor_exterior     import Estado 

# PERSONAGENS
from motor_exterior     import Personagem

# CÓDIGO COPIADO
from motor_exterior     import Linkzin

# ALIADOS / INIMIGOS
from perso_box          import Aliado , Inimigo

# PYGAME
from pygame             import Surface  as Superficie 
from pygame             import K_UP     as CIMA , K_DOWN as BAIXO , K_LEFT as ESQUERDA , K_RIGHT as DIREITA
from pygame.transform   import scale    as imagem_escala
from pygame.image       import load     as carregar_imagem


'=== CÓGIGO REAL ==='


class PG_Plus( Printar_Geral ):
    def __init__( _ , aliados: tuple[Aliado] , inimigos: tuple[Inimigo] , 
                                tamanhos : tuple[tuple[int,int]] , posicoes : tuple[tuple[int,int]] ,
                                        evs_gravados : list[list[ int , int ] , list[ int , int ]]):

        super().__init__( aliados , inimigos , 
                                tamanhos= tamanhos , posicoes= posicoes , evs_gravados= evs_gravados )

    @staticmethod
    def tamanho( ): # usados para definir a escada dos personagens na tela
        return ...  # EX: ( (80,80) , (80,80) , ... ) 

    @staticmethod
    def posicao( ): # usados para printar as imagens dos aliados e inimigos na tela                       
        return ...  # EX: ( ((300,200),(200,300),(300,400)) , ((900,200),(1000,300),(900,400)) , ... )  

    @staticmethod
    def evs( ):     # usados pra definir os ev's usados pelos personagens
        return ...  # EX: [[ [ CIMA , 1 ] , [ BAIXO , -1 ] ] , [ [ CIMA , 1 ] , [ BAIXO , -1 ] ] , ... ]

    def retornar_expecifico( index : int ):
        def second( funcao : function ):
            def decorador( *args , **kwargs ):
                _ : Printar_Geral = args[0]

                original    = _.index
                _.index     = index
        
                resultado   = funcao( *args , **kwargs )

                _.index     = original
        
                return resultado

            return decorador

        return second

    @property
    @retornar_expecifico( 0 )
    def todos_aliados( _ ):
        return _.persos

    @todos_aliados.getter
    @retornar_expecifico( 0 )
    def aliado_selecionado( _ ):
        return _.conjunto_atual.perso_selecionado()

    @property
    @retornar_expecifico( 0 )
    def posicao_aliada( _ ):
        return _.posicao_generica

    @posicao_aliada.setter
    @retornar_expecifico( 0 )
    def posicao_aliada( _ , novo ):
        _.conjunto_atual.selecionado = novo

    @property
    @retornar_expecifico( 1 )
    def todos_inimigos( _ ):
        return _.persos

    @todos_inimigos.getter
    @retornar_expecifico( 1 )
    def inimigo_selecionado( _ ):
        return _.conjunto_atual.perso_selecionado()

    @property
    @retornar_expecifico( 1 )
    def posicao_inimiga( _ ):
        return _.posicao_generica

    @posicao_aliada.setter
    @retornar_expecifico( 1 )
    def posicao_inimiga( _ , novo ):
        _.conjunto_atual.selecionado = novo

    def perso_estados( _ , index_desejada : int ) -> list[Estado]:
        resultado = []
        n         = -1
        for pp in _.persos:
            n += 1

            if pp.vida == 0 :
                resultado.append( Estado.Down )

                continue

            elif _.fase_escolha and _.index == index_desejada:
                resultado.append( Estado.Selecionada if n == _.posicao_generica else Estado.Escolhivel )

                continue

            resultado.append( Estado.Idle )

        return resultado

    @property
    @retornar_expecifico( 0 )
    def estados_aliados( _ ) -> list[Estado]:
        return _.perso_estados( 0 )

    @property
    @retornar_expecifico( 1 )
    def estados_inimigos( _ ) -> list[Estado]:
        return _.perso_estados( 1 )

    def printar_combatentes( _ , screen : Superficie ):
        original = _.index

        _.index = 0
        _.alterar_estados( _.estados_aliados )

        _.index = 1
        _.alterar_estados( _.estados_inimigos)

        _.index = original
        
        _.printar_todos( screen )

    def __call__( _ , screen : Superficie ):
        _.printar_combatentes( screen )
        
class Mostrar_Combatentes( PG_Plus ):
    def __init__( _ , aliados: tuple[Aliado] , inimigos : tuple[Inimigo] , chefao = False ):
        super().__init__( 
            aliados , inimigos , 
                    _.tamanho( chefao ), _.posicao( chefao ) , _.evs( chefao ) )

    @staticmethod
    def tamanho( chefao ):  # usados para definir a escada dos personagens na tela
        if chefao:
            return ((80,80),    # aliados
                    (111,207))  # CHEFE
        
        return ((80,80),        # aliados
                (80,80))        # inimigos

    @staticmethod
    def posicao( chefao ): # usados para printar as imagens dos aliados e inimigos na tela    
        if chefao:
            return (((300,200),(600,400),(900,200)),        # aliados
                        ((600,150),))                       # CHEFE      
             
        return (((300,200),(200,300),(300,400)),            # aliados
                        ((900,200),(1000,300),(900,400)))   # inimigos

    @staticmethod
    def evs( chefao ): # usados pra definir os ev's usados pelos personagens
        if chefao:
            return [[ 
                    [ DIREITA , -1 ] , [ ESQUERDA , 1 ]], # aliados
                [[ None , 0 ]]]                           # CHEFE
        
        return [[
                    [ CIMA , 1 ] , [ BAIXO , -1 ]],       # aliados
                [[ CIMA , 1 ] , [ BAIXO , -1 ]]]          # inimigos


class Mostrar_Selecao( Printar_Geral ):
    def __init__( _ , possiveis_escolhas : tuple[Personagem]):
        super().__init__( possiveis_escolhas , tamanhos= _.tamanho() , posicoes= _.posicao() , evs_gravados= _.evs() )

        _.__estrutura = carregar_imagem(
                    Linkzin( 'banco_dados' , 'Cenarios' , 'introcomp_menu2.png' , act_dir = True )) 

        _.armazenamento = []
        _.fase_escolha  = True

    @staticmethod
    def tamanho() -> tuple:
        return (( 100 , 100 ),)

    @staticmethod
    def tamanho_estrutura() -> tuple:
        return (( 200, 590 ),)

    @staticmethod
    def posicao( ): # usados para printar as imagens dos aliados e das estruturas na tela    
                           
        return (((100,120),(350,120),(600,120),(850,120),(1100,120)),            # aliados
                        ((50,100),(300,100),(550,100),(800,100),(1050,100)))     # estrutura

    @staticmethod
    def evs( ): # usados pra definir os ev's usados pelos personagens
        return [[ [ DIREITA , -1 ] , [ ESQUERDA , 1 ] ]]  # aliados

    @property
    def quantidade_persos( _ ):
        return len(_.armazenamento)

    def printar_estrutura( _ , screen : Superficie , pos_expecifica : int ):
        screen.blit( imagem_escala( _.__estrutura , _.tamanho_estrutura() ) , _.posicao()[1][pos_expecifica] )
    
    def selecionar( _ ):
        perso = _.persos[_.posicao_generica]

        if perso not in _.armazenamento:
            _.armazenamento.append( perso )

    def retornar_estado( _ , posicao ) -> Estado:
        if _.posicao_generica == posicao:
            return Estado.Selecionada if _.persos[_.posicao_generica] in _.armazenamento else Estado.Escolhivel
        
        if _.persos[posicao] in _.armazenamento:
            return Estado.Idle

        return Estado.Down

    def printar_selecao_individual( _ , screen : Superficie , index : int ):
        _.printar_estrutura( screen , index )

        _.persos[index].estado_atual = _.retornar_estado( index )

        pos = 140
        for stat in _.persos[index].STATUS.values():
            stat.mostrar_imagem( 
                    screen ,
                    (   _.posicao()[1][index][0] + 60   ,
                        _.posicao()[1][index][1] + pos ))
                
            pos += 90

        original = _.posicao_generica
        _.posicao_generica = index
        _.printar_solo( screen )
        _.posicao_generica = original

    def printar_todas_selecoes( _ , screen : Superficie ):
        for n in range(len(_.persos)):
            _.printar_selecao_individual( screen , n )
            
    def __call__( _ , screen : Superficie ):
        _.printar_todas_selecoes ( screen )
    

"""class Printar:
    def __init__( _ , aliados_max : int , inimigos_max : int):
        _.escolher_alvos    = None  # ALIADOS = FALSE / INIMIGOS = TRUE / NENHUM = NONE
        
        _.maximo_aliado     = aliados_max
        _.maximo_inimigo    = inimigos_max
        
        _.index_selecionada = 0

    @staticmethod
    def tamanho() -> tuple:
        ...

    @staticmethod
    def posicao() -> tuple:
        ...

    '''@property
    def contagem( _ ):
        estados = _.inimigos_estados if _.escolher_alvos else _.aliados_estados

        estados[_.CONTAGEM] = Estado.Selecionada 

        return _.CONTAGEM'''

    @property
    def alvos_idle( _ ):
        return _.escolher_alvos == None

    def mudar_selecionado( _ , evento : Event ):
        if evento == BAIXO:
            resultado = 1
        elif evento == CIMA:
            resultado = -1
        
        _.index_selecionada += resultado

        maximo = _.maximo_inimigo - 1 if _.escolher_alvos else _.maximo_aliado - 1 

        if _.index_selecionada > maximo:
            _.index_selecionada = 0
        elif _.index_selecionada < 0:
            _.index_selecionada = maximo

    @property
    def aliados_estados( _ ):
        return [ Estado.Selecionada if numero == _.index_selecionada else Estado.Escolhivel for numero in range( 0 , _.maximo_aliado ) ]
    
    @property
    def inimigos_estados( _ ):
        return [ Estado.Selecionada if numero == _.index_selecionada else Estado.Escolhivel for numero in range( 0 , _.maximo_inimigo ) ]

    def alterar_escolha( _ , nova_escolha = True):
        _.escolher_alvos = nova_escolha

    def resetar( _ ):
        _.escolher_alvos    = None # ALIADOS = FALSE / INIMIGOS = TRUE / NENHUM = NONE
        _.index_selecionada = 0

    def print_singular( _ , screen:Superficie , alvo: Personagem, numero : int, posicao: int):
        if alvo.vida == 0:
            alvo.estado_atual = Estado.Down

        posicao_alvo : tuple = _.posicao()[posicao][numero] 

        # PRINTANDO O ALVO
        alvo.coordenadas = posicao_alvo

        alvo.mostrar_animacao( screen , _.tamanho() )
        # PRINTANDO O ALVO

        if alvo.vida > 0:
            alvo.estado_atual = Estado.Idle


    def __call__( _ , screen : Superficie, aliados: tuple , inimigos: tuple ):
        ...


    def __repr__( _ ) -> str:
        ...

class Printar_Combatentes(Printar):
    def __init__( _ ):
        super().__init__( 3 , 3 )

       
    @staticmethod
    def tamanho( ):
        return (80,80)

    @staticmethod
    def posicao( ): # usados para printar as imagens dos aliados e inimigos na tela                       
        return (((300,200),(200,300),(300,400)),            # aliados
                        ((900,200),(1000,300),(900,400)))   # inimigos

    def mudar_selecionado( _ , evento : Event ):
        super().mudar_selecionado( evento )

    @property
    def aliados_estados( _ ):
        return super().aliados_estados
    
    @property
    def inimigos_estados( _ ):
        return super().inimigos_estados

    def alterar_escolha( _ , nova_escolha = True):
        return super().alterar_escolha( nova_escolha )

    def resetar( _ ):
        super().resetar( )
                                    

    def print_singular( _ , screen:Superficie , alvo: Personagem, numero : int, posicao: int):
        super().print_singular( screen , alvo , numero, posicao)

    def __call__( _ , screen : Superficie , aliados: tuple , inimigos: tuple ):
        for numero in range(0,3):
            aliado : Personagem = aliados[numero]  
            inimigo: Personagem = inimigos[numero] 

            if _.escolher_alvos     == True:
                inimigo.estado_atual    = _.inimigos_estados[numero]
            elif _.escolher_alvos   == False:
                aliado.estado_atual     = _.aliados_estados[numero]
            elif _.escolher_alvos   == None:
                aliado.estado_atual     = Estado.Idle
                inimigo.estado_atual    = Estado.Idle
            
            _.print_singular( screen , aliado  , numero , 0 )
            _.print_singular( screen , inimigo , numero , 1 )


    def __repr__( _ ) -> str:
        return f'Printar_Combatentes()'


'=== PRINTAR CHEFÃO ==='


class Printar_Chefao(Printar):
    def __init__(_):
        super().__init__( 3 , 1 )


    @staticmethod
    def tamanho( ):
        return (80,80)

    @staticmethod
    def tamanho_chefe( ):
        return (111,207)

    @staticmethod
    def posicao( ): # usados para printar as imagens dos aliados e inimigos na tela                       
        return (((300,200),(600,400),(900,200)),        # aliados
                    ((600,150)))                        # CHEFE

    def mudar_selecionado( _ , evento : Event ):
        super().mudar_selecionado( evento )

    @property
    def aliados_estados( _ ):
        return super().aliados_estados
    
    @property
    def inimigos_estados( _ ):
        return super().inimigos_estados

    def alterar_escolha( _ , nova_escolha = True):
        return super().alterar_escolha( nova_escolha )

    def resetar( _ ):
        super().resetar( )
                                    
    def print_singular( _ , screen:Superficie , alvo: Personagem, numero : int, posicao: int):
        super().print_singular( screen , alvo , numero, posicao )

    def __call__( _ , screen : Superficie, aliados: tuple , chefe: Personagem ):
        for numero in range(0,3):
            aliado : Personagem = aliados[numero]  

            if _.escolher_alvos   == False:
                aliado.estado_atual     = _.aliados_estados[numero]
            elif _.escolher_alvos   == None:
                aliado.estado_atual     = Estado.Idle
            
            _.print_singular( screen , aliado  , numero , 0 )
            
        # PRINT DO CHEFE
        chefe : Personagem = chefe

        if _.escolher_alvos     == True:
            chefe.estado_atual  = _.inimigos_estados[0]
        elif _.escolher_alvos   == None:
            chefe.estado_atual  = Estado.Idle

        chefe.coordenadas = _.posicao()[1]
        chefe.mostrar_animacao( screen , _.tamanho_chefe() )

    def __repr__( _ ) -> str:
        return f'Printar_Chefão()'


'=== PRINTAR SELEÇÃO PERSO ==='


class Printar_Seleção_Perso(Printar):
    def __init__( _ ):
        super().__init__( 5 , 0 )

        _.__estrutura = carregar_imagem(
                    Linkzin( 'banco_dados' , 'Cenarios' , 'introcomp_menu2.png' , act_dir = True)) 

    @staticmethod
    def tamanho() -> tuple:
        return ( 100 , 100 )

    @staticmethod
    def tamanho_estrutura() -> tuple:
        return ( 200, 590 )

    @staticmethod
    def posicao( ): # usados para printar as imagens dos aliados e das estruturas na tela                       
        return (((100,120),(350,120),(600,120),(850,120),(1100,120)),            # aliados
                        ((50,100),(300,100),(550,100),(800,100),(1050,100)))     # estrutura
    @property
    def aliados_estados( _ ):
        return super().aliados_estados

    def print_singular(_, screen: Superficie, alvo: Personagem, numero: int, posicao: int):
        super().print_singular(screen, alvo, numero, posicao)

    def __call__( _ , screen : Superficie , aliados: dict , index_selecionada: int , aliados_escolhidos: list):
        _.index_selecionada = index_selecionada

        opcoes_totais = [aliados[ally].TIPO() for ally in aliados]

        for numero in range( 0 , _.maximo_aliado ):
            opção_traduzida = opcoes_totais[numero]
            
            aliado : Personagem = aliados[opção_traduzida]  
            if any([aliado.TIPO() == ally_esco.TIPO() for ally_esco in aliados_escolhidos]):
                aliado.estado_atual = _.aliados_estados[numero]
            else:
                aliado.estado_atual = Estado.Down

            screen.blit( imagem_escala( _.__estrutura , _.tamanho_estrutura() ) , _.posicao()[1][numero] )

            _.print_singular( screen , aliado , numero , 0 )

            pos = 140
            for stats in aliado.STATUS:
                status_concreto = aliado.STATUS[stats]

                status_concreto.mostrar_imagem( 
                    screen ,
                    (   _.posicao()[1][numero][0] + 60   ,
                        _.posicao()[1][numero][1] + pos )
                )

                pos += 90"""


'=== TESTES ==='


if __name__ == "__main__":
    from motor_exterior import Micro_Cena
    from pygame import QUIT as SAIR_X , Clock
    import pygame
    from perso_box import Paladino,Ladino,Maga,Suporte,Caçadora
    from perso_box import Esqueleto , Lady_Medusa

    from pygame import K_RETURN as ENTER
    
    from motor_exterior import Imagem_Opcoes as IOp

    def teste(
        screen :Superficie, 
            info_extra : ... = None,
                index = None,
                    eventos:list = None):
        '''for event in eventos:
            if event.type == SAIR_X: # pygame.QUIT
                return False'''

        BP : Mostrar_Combatentes    = info_extra[0]
        aliados                       = info_extra[1]
        'inimigos                    = info_extra[1][1]'
        
        '''BP(screen,
            aliados,
            *inimigos)'''

        BP(screen,   # screen -> Surface 
            aliados, # aliados -> dict
            0,       # index_selecionado -> int
            [])      # aliados_escolhidos -> list

        return True

    pygame.init()

    screen = pygame.display.set_mode((1280, 720))
    clock  = Clock()

    # CÓDIGO PARA TESTAR

    imagem = IOp(carregar_imagem('banco_dados/Cenarios/cena_battle.png'))

    A = Micro_Cena( teste , imagem , 0 )

    personagens = ((Paladino(),Ladino(),Maga()),(Esqueleto(),))
    "BP = Mostrar_Tradcional( personagens[0] , personagens[1])"
    BP = Mostrar_Selecao( personagens[0] )

    '''aliados_estrutura =  {
                Perso.Paladino: Paladino()  ,
                Perso.Ladino  : Ladino()    ,
                Perso.Caçadora: Caçadora()  ,
                Perso.Maga    : Maga()      ,
                Perso.Suporte : Suporte()
                }'''

    '''BP.index = 1
    BP.fase_escolha = True'''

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

            if event.type == pygame.KEYUP:
                BP.mudar_selecionado( event.key )

                if event.key == ENTER:
                    BP.selecionar()

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("purple")

        # RENDER YOUR GAME HERE

        BP( screen )
        'print(BP.armazenamento)'

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()
          