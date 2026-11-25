from __future__ import annotations

from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# COMPARTILHADO
from codigo_compartilhado   import Imagem_Opcoes as IOp

# PARENTE
try:
    from cenas_fundidas     import Micro_Cena       as MC , Cena_Fundida as CF
    from rolo_cenas         import Rolo_Cenas       as RC
except ModuleNotFoundError:
    
    from .rolo_cenas        import Rolo_Cenas       as RC

# PYGAME
import pygame
from pygame                 import Surface          as Superficie , K_RETURN as ENTER
from pygame.event           import get              as capturar_evento
from pygame.event           import Event            as Evento 


' === CÓDIGO REAL === '

    
class Rodar_Cenas(RC): # RR = Auxilia Na execução das Fases
    '### Parte do Ambiente_Interativo que cuida da execução de Fases'

    running             = True                  # define se a Fase deve continuar rodando
    ultimo_evento       = None                  # variavel dedicada a guardar eventos

    def __init__( _ , *fases_totais : MC | CF , fases_auxiliares : MC | CF = [] ) -> None:
        super().__init__( fases_totais )

        _.auxiliares = RC( fases_auxiliares )  # rolo especializado em eventos instantaneos, que não afetam o loop.'
    
    @staticmethod
    def novo_evento( ) -> list:
        '* retorna uma lista de eventos capturados pelo pygame'
        return capturar_evento() 

    @staticmethod
    def AUTO_X( todos_eventos : list ) -> bool:
        '* verifica se foi apertado o botão de "X" da superficie'
        for evento in todos_eventos:
            if evento.type == pygame.QUIT:
                return False

        return True
    
    @staticmethod
    def posic_via_ev( rolo_cenas : RC , varios_eventos: list , auto_posic = True ) -> int | None:
        '* altera a posicao da corrente caso o Evento coincida com algum dos eventos gravados no Rolo_Cenas.'
        posicao_elo = None
        for evento in varios_eventos:
            evento : Evento

            posicao_elo = rolo_cenas.procurar( evento , converter_int = True )

            if type(posicao_elo) == int:
                rolo_cenas.posicao_Corrente = posicao_elo if auto_posic else rolo_cenas.posicao_Corrente

                break

        return posicao_elo
    
    @staticmethod
    def rodar_simples( cena : MC | CF , parente : Rodar_Cenas , receber_screen : Superficie , info_extra = None , novo_evento: list = None ) -> bool:
        '* roda a fase alem de filtrar os eventos caso essa fase contenha eventos gravados'
        # receber screen = tela do jogo / Surface do pygame
        # info_extra     = espaço extra para passar informações únicas e à gosto do criador
        # index          = ...
        # novo_evento    = lista de eventos que foram capturados no loop principal do jogo, e que podem ser usados para interagir com a fase

        if any( [ev != None for ev in cena.evs] ) and type(novo_evento) == None:
            novo_evento = [ ev for ev in novo_evento if cena.verificar_evento( ev )]

        return cena( receber_screen , info_extra , parente , novo_evento )

    def posicionar( _ , novo_index ):
        '* move a posição do rolo de acordo com o index provido'
        if type( novo_index ) == int:
            if novo_index >= 0:
                _.avançar( novo_index )
            else:
                _.retroceder( novo_index * -1 )
        elif type(novo_index) == Evento or type(novo_index) == list:
            if type(novo_index) == Evento:
                novo_index = [ novo_index ]

            _.posic_via_ev( _ , novo_index )

    def resetar_corrente( _ ):
        '* volta a posição da corrente para 0 e (re)ativa o running'
        _.posicao_Corrente  = 0
        _.running           = True

    def retornar_rolo( _ , aux = False ):
        '* retorna as fases normais ou os auxiliares'
        return _ if aux == False else _.auxiliares

    def cena_tradicional( _ , receber_screen : Superficie , info_extra = None , novo_evento: list = None ) -> bool:
        '* versão não estatica de "rodar_simples"'
        return _.rodar_simples( _.atual , _ , receber_screen , info_extra , novo_evento )

    def auxiliar( _ , receber_screen : Superficie , novo_evento: list , info_extra : ... = None ) -> bool:
        '* focado para cenas/eventos que não alteram o loop principal. Sempre retorna True'

        pos = _.posic_via_ev( _.auxiliares , novo_evento , auto_posic = False )

        aux : MC = _.auxiliares[pos]

        if type(aux) == MC:
            aux.rodar_elo( receber_screen , info_extra , _ , novo_evento ) # True e False são irrelevantes
        
        return True

    def retornar_origem( _ , resultado : bool ) -> bool:
        '* se existir elo principal -> False volta ao elo principal. Loop será encerrado apenas quando o elo principal retornar False'
        
        teste = _.atual != _.principal
        if teste and resultado == False:
            _.posicionar( _.principal.posicao_Corrente )

        return True if teste else resultado

    def adcionar( _ , *novo_elo : MC | CF , auxiliar = False ):
        '* adciona novos elos pra cena'
        alvo = _.retornar_rolo( auxiliar )

        for elo in novo_elo:
            alvo.adc_elo( elo )

    def remover( _ , *elos_existentes : MC | CF , auxiliar = False ):
        '* remove elos existentes dentro da cena'
        alvo = _.retornar_rolo( auxiliar )
        
        for elo in elos_existentes:
            alvo.rmv_elo( elo )

    
' === TESTES === '


if __name__ == '__main__':
    import pygame
    from os                     import getcwd
    from pygame.event           import get      as capturar_evento
    from pygame.time            import Clock    as Relogio
    from codigo_compartilhado   import Linkzin
    from pygame.image           import load     as carregar_imagem 
    from pygame                 import Surface  as Superficie , KEYDOWN as TECLA_SEGURADA , KEYUP as TECLA_APERTADA , K_LEFT as ESQUERDA , K_RIGHT as DIREITA , K_RETURN as ENTER

    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True

    def fase(
        screen :Superficie, 
            info_extra : ...        = None,
                parente : RC        = None,
                    eventos:list    = None):
        
        '''for evento in eventos:
            if evento.type == TECLA_SEGURADA:
                if evento.key == ENTER:
                    print('Entrou na fase 2')
                    parente.posicao_Corrente = 1'''

        return True

    def fase_2(
        screen :Superficie, 
            info_extra : ...        = None,
                parente : RC        = None,
                    eventos:list    = None):
        
        '''for evento in eventos:
            if evento.type == TECLA_SEGURADA:
                if evento.key == ENTER:
                    print('Entrou na fase original')
                    parente.posicao_Corrente = 0'''

        print('222222222222')

        return True
    
    imagem = IOp(carregar_imagem('banco_dados/Cenarios/cena_battle.png'))
    
    A = MC( fase   , imagem , 0 )
    B = MC( fase_2 , imagem , 1  , ENTER )

    D = Rodar_Cenas( A , B )

    'D.posicionar( -1 )'

    print(len(D))
    
    #  GAME LOOP
    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window

        eventos = Rodar_Cenas.novo_evento()
        '''for event in eventos:
            event : Evento

            if event.type == pygame.QUIT:
                running = False

                break'''
        if Rodar_Cenas.AUTO_X( eventos ) == False:
            running = False
            
            break

        screen.fill("purple")

        'Rodar_Cenas.rodar_simples( A , None , screen )'

        '''D.auxiliar( screen , eventos)'''

        D.posicionar( eventos )

        D.cena_tradicional( screen )

        pygame.display.flip()

    pygame.quit()
      

