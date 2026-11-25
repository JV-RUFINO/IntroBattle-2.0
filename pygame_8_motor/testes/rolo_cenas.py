from __future__ import annotations

from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# COMPARTILHADO
from    codigo_compartilhado    import filtrar_classe
from    codigo_compartilhado    import acao_classe
from    codigo_compartilhado    import Imagem_Opcoes    as Iop 

# PARENTE
try:
    from cenas_fundidas         import Cena_Fundida     as CF , Micro_Cena as MC
except ModuleNotFoundError:
    from .cenas_fundidas        import Cena_Fundida     as CF , Micro_Cena as MC

# PYGAME
from    pygame.image            import load             as carregar_imagem
from    pygame.event            import Event            as Evento 


' === CÓDIGO REAL === '

    
class Rolo_Cenas: # RC = Conjunto de Fases / Micro_Cenas(MC)
    '### Conjunto de Fases'
    posicao_Corrente = 0 # Micro_Cena atual que está sendo executado    

    def __init__( _ , *elos : list[MC | CF] ):
        try:
            while not(any([type(elos[0]) == MC , type(elos[0]) == CF])):
                elos = elos[0]
        except IndexError:
            pass
        
        _.fases = list(elos)

        for elo in _.fases:
            elo : MC

            elo.posicionar( _ )
 
    def __filtrar_micro_cena( _ , funcao : function ) -> MC | None :
        '* com base no fases de MCs , retorna o primeiro MC que corresponda as exigencias definidas pela função.'
        res = filtrar_classe( _.fases , funcao )
        '''print(funcao)
        print(res)'''
        return None if len(res) == 0 else res[0] # MC() / None

    def __acao_geral_mc( _ , funcao_mc : str , parametro: ... ) -> None:
        '* repete a mesma ação para todos os MCs guardados'
        acao_classe( _.fases , funcao_mc , parametro )

    def __mover_posicao_corrente( fase ):
        def decorator( *args , **kwargs ) -> bool:
            _       : Rolo_Cenas = args[0]
            numero  : int        = 1 if len(args) == 1 else args[1]

            fase( _ , numero )

            if _.posicao_Corrente <= 0:
                _.posicao_Corrente = 0
            elif _.posicao_Corrente >= len(_.fases):
                _.posicao_Corrente = len(_.fases) - 1

            return numero
            
        return decorator

    @property
    def atual( _ ) -> CF | MC | None: 
        '* retorna o MC que está sendo/será executado'
        return _.__filtrar_micro_cena( lambda x: x.posicao_Corrente == _.posicao_Corrente ) 

    @property
    def principal( _ ) -> CF | MC | None:
        '* retorna o primeiro MC dentro da lista' 
        return _.__filtrar_micro_cena( lambda y: y.principal )

    @property
    def funcoes_originais( _ ) -> list[function]:
        '* retorna as funções dentro dos MCs'
        return [ fun.função_original for fun in _.fases ]
    
    @property
    def backgrounds( _ ) -> list[Iop] | None:
        '* retorna a imagem/background dentro dos MCs'
        return [ elo.background for elo in _.fases ]
    
    @property
    def imagem_atual( _ ) -> Iop:
        '* retorna a imagem usada dentro da fase/MC'
        return _.backgrounds[_.posicao_Corrente]

    def procurar( _ , pista : ... , converter_int = False ) -> CF | MC | None:
        '* procura uma fase com base na pista trazida e retorna uma fase ou a sua posição dentro do rolo'
        '''
        int     = a posição diante do fases   / Ex: procurar(0)    -> primeiro elo no fases
        str     = nome da função desejada       / Ex: procurar("ex") -> MC com nome "ex"
        Evento  = procura se existe um elo com esse evento / Ex: procurar( K_RETURN ) -> MC com evento gravado K_RETURN
        '''
        
        tipo = [int , str , Evento]
        acao = [ lambda z: z.posicao_Corrente == pista , 
                    lambda w: w.nome == pista , 
                        lambda ç: ç.verificar_evento( pista ) ]

        for numero in range(len(tipo)):
            if type(pista) == tipo[numero]:
                micro_cena = _.__filtrar_micro_cena( acao[numero] )

                if micro_cena != None and converter_int:
                    micro_cena = micro_cena.posicao_Corrente

                return micro_cena 
    
    def eventos_gravados( _ , formato = list , condicao = any ) -> list[tuple[Evento,Evento]]:
        '''* retorna todos os eventos gravados dentro dos MCs
        -
        * formato  -> list , tuple , dict , ...
        -
        * condicao -> any , all ou None(nenhuma condição será aplicada)
        '''
        resultado = [ elo.evs for elo in _.fases ] if condicao == None else [ elo.evs for elo in _.fases if condicao([ev != None for ev in elo.evs]) ]

        if formato == dict:
            return { _.fases[numero].nome : resultado[numero] for numero in range(len(resultado))}

        return formato(resultado)
        
    def redimensionar_backg_all( _ , superficie ):
        '* redimenciona todos os backgrounds'
        _.__acao_geral_mc( 'redimensionar_backg' , superficie )

    def definir_posicao_geral( _ ) -> None:  
        '* posiciona todos os MCs'
        _.__acao_geral_mc( 'posicionar' , _ )

    @__mover_posicao_corrente
    def avançar( _ , distancia: int = 1 ) -> int:
        _.posicao_Corrente += distancia

    @__mover_posicao_corrente
    def retroceder( _ , distancia: int = 1 ) -> int:
        _.posicao_Corrente -= distancia
    
    def adc_elo( _ , elo : MC | CF ) -> None:
        _.fases.append( elo )

        elo.posicionar( _ )

    def rmv_elo( _ , elo_existente : MC | CF ) -> None:
        _.fases.remove( elo_existente )

        _.definir_posicao_geral()

    def __add__( _ , novo_elo : MC | CF ):
        _.adc_elo( novo_elo )

    def __sub__( _ , elo_extrair : MC | CF ):
        _.rmv_elo( elo_extrair )

    def __contains__( _ , elo : MC ) -> bool:
        return elo in _.fases

    def __getitem__( _ , posicao ) -> ...:
        return _.procurar( posicao )

    def __len__( _ ):
        return len(_.fases)

    def __iter__( _ ):
        for fase in _.fases:
            yield fase

    def __repr__( _ ):
        return f'{type(_).__name__}({_.fases})'


' === TESTES === '


if __name__ == '__main__':
    import pygame
    from os                     import getcwd
    from pygame.event           import get      as capturar_evento
    from pygame.time            import Clock    as Relogio
    from codigo_compartilhado   import Linkzin
    from pygame.image           import load     as carregar_imagem 
    from pygame                 import Surface  as Superficie , KEYDOWN as TECLA_SEGURADA , KEYUP as TECLA_APERTADA , K_LEFT as ESQUERDA , K_RIGHT as DIREITA , K_RETURN as ENTER

    def fase(
        screen :Superficie, 
            info_extra : ... = None,
                index : int = None,
                    eventos:list = None):
            '''for evento in eventos:
                if evento.type == TECLA_APERTADA:
                    if evento.key == ENTER:
                        index[1]'''
    
            "print('Fase rodando')"
    
            return True

    def fase_2(
            screen :Superficie, 
                info_extra : ... = None,
                    index : int = None,
                        eventos:list = None):
                """for evento in eventos:
                    if evento.type == KEYUP:
                        '''if evento.key == ENTER:
                            C = Caçadora()
                            index.CT = C.dialogo_combate()
        
                            index[1]'''"""
        
                print('222222222222')
        
                return True

    imagem = Iop(carregar_imagem('banco_dados/Cenarios/cena_battle.png'))
    
    A = MC( fase   , imagem , 0 , None , TECLA_APERTADA)
    B = MC( fase_2 , imagem , 0 , ENTER )

    C = B + A # A primeira Cena é a representante

    D = Rolo_Cenas( C )

    # Example file showing a basic pygame "game loop"
    import pygame

    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True

    D.adc_elo(A)

    D.rmv_elo( A )

    print(D.fases)

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window

        'print(type(pygame.event.get()))'
        eventos = pygame.event.get()

        'print(eventos)'

        '''if A.verificar_evento(eventos):
            print(":)")'''
        
        for event in eventos:
            event : Evento

            if event.type == pygame.QUIT:
                running = False

                break

            '''if event.type == TECLA_APERTADA:
                if event.key == ENTER:
                    running = False

                    break'''
        screen.fill("purple")
        
        'D.principal( screen )'

        # fill the screen with a color to wipe away anything from last frame
        ''

        # RENDER YOUR GAME HERE
        'C( screen , novo_evento = eventos ,index= C.estoque_elos)'

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()
      

