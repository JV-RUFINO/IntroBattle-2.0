from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

# CRIADORES BATALHA
from motor_exterior     import Criar_Fase, Ambiente_Interativo as AI
from criadores_batalha  import Mostrar_Selecao      as MS
from motor_exterior     import Seleção_Horizontal   as SH
from motor_exterior     import Cor_Opcoes

# PERSONAGENS
from perso_box          import Caçadora
from perso_box          import Ladino
from perso_box          import Maga
from perso_box          import Paladino
from perso_box          import Suporte

# ESSENCIAIS
from motor_exterior     import Perso

# PYGAME
import pygame
from pygame             import Surface  as Superficie, Color as Cor, Rect as Retangulo
from pygame             import KEYUP    as TECLA_APERTADA, K_LEFT as ESQUERDA , K_RIGHT as DIREITA, QUIT as SAIR_X , K_RETURN as ENTER
from pygame.event       import Event
from pygame             import Font     as Fonte


'=== CÓDIGO REAL ==='


def criar_persos():
    return (
        Paladino()  ,
        Ladino()    ,
        Caçadora()  ,
        Maga()      ,
        Suporte()
    )

@Criar_Fase( 'teste 7' , ev_tipo= TECLA_APERTADA )
def Selecionar_Personagens(
        screen :Superficie, 
            info_extra : ...        = None,
                parente : AI        = None,
                    eventos:list    = None):
    
    opcoes  : SH    = info_extra[0]
    ms      : MS    = info_extra[1]

    if len(ms.armazenamento) >= 3:
        return False
    else:
        parente.index = 1

    return True
    
@Selecionar_Personagens.Nova_Fase( 'teste 7' , ev_tipo= TECLA_APERTADA )
def Pausa_Personagens(
    screen :Superficie, 
        info_extra : ...        = None,
            parente : AI        = None,
                eventos:list    = None):

    opcoes  : SH        = info_extra[0]
    ms      : MS        = info_extra[1]

    fonte               = opcoes.botao_focado.fonte()
    todos_retangulos    = ( Retangulo( 150 , n , 0 , 0 ) for n in range( 200 , 501 , 100 ) )
    frase               = 'APERTE QUALQUER TECLA PARA CONTINUAR'

    ms( screen )

    for rec in todos_retangulos:
        screen.blit( 
            fonte.render( f'{frase}', 
                True , opcoes.cor_texto.cor , opcoes.cor_texto.cor_alternativa ) , rec )

    return True

@Pausa_Personagens.Nova_Fase( 'teste 3 ps' , ev_tipo= TECLA_APERTADA )
def Escolher_Personagens(
    screen :Superficie, 
        info_extra : ...        = None,
            parente : AI        = None,
                eventos:list    = None):

    opcoes  : SH    = info_extra[0]
    ms      : MS    = info_extra[1]

    if len(ms.armazenamento) >= 3:
        parente.index = 0 # RETORNA PRA CENTRAL DE CONTROLE E FINALIZA A FASE

    # AGORA SIM VEM O CÓDIGO
    fonte : Fonte             = opcoes.botao_focado.fonte()

    # PRINTANDO NA TELA
    cor_assinatura : Cor      = ms.persos[opcoes.foco].cor_assinatura()
    opcoes.cor_texto.moldavel = cor_assinatura
    
    screen.blit( 
            fonte.render( f'ESCOLHA SEUS ALIADOS: { ms.quantidade_persos }', 
                        False , cor_assinatura ) , Retangulo(380,50,0,0))

    opcoes( screen , eventos )

    ms( screen )

    # PRINTANDO NA TELA

    return True
    
@Selecionar_Personagens.Fase_Auxiliar()
def Eventos_Perso(
            screen :Superficie, 
                info_extra : ...        = None,
                    parente : AI        = None,
                        eventos:list    = None):

    opcoes  : SH = info_extra[0]
    ms      : MS = info_extra[1]
    
    if parente.index == 1:
        cor_assinatura : Cor = ms.persos[opcoes.foco].cor_assinatura() # Cor( int ,int , int)
        opcoes.base          = type(opcoes.base)(cor_assinatura)
        
        parente.index = 2

    elif parente.index == 2:
        for ev in eventos:
            ev : Event

            if ev.type == TECLA_APERTADA:
                res = ms.mudar_selecionado( ev.key )

                if ev.key == ENTER:
                    ms.selecionar( )

                if res != False:
                    opcoes.foco -= res 

                    cor_assinatura : Cor = ms.persos[opcoes.foco].cor_assinatura() # Cor( int ,int , int)
                    opcoes.base          = type(opcoes.base)(cor_assinatura)

    
'=== TESTES ==='


if __name__ == "__main__":
    from   pygame.display     import set_mode as definir_janela , set_caption as definir_titulo
    import pygame

    # pygame setup
    pygame.init()
    
    screen = definir_janela((1280, 720))
    definir_titulo("IntroBattle")

    opcoes  = SH("1",'2','3','4','5',dimensao_geral=Retangulo(50,100,200,500), base= Cor(100,100,175), cor_texto= (100,0,0), espaçamento= 50)
    
    psp     = MS( criar_persos() )

    Selecionar_Personagens( screen , [ opcoes , psp ] )

    pygame.quit()