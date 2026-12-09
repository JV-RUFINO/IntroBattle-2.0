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


# MOTOR EXTERIOR
from motor_exterior         import Caixa_Texto
from motor_exterior         import Criar_Fase , Ambiente_Interativo as AI
from motor_exterior         import Seleção_Horizontal
from motor_exterior         import Personagem
from motor_exterior         import Combate , Estado

# CRIADORES BATALHA
from criadores_batalha      import Criar_Batalha
from criadores_batalha      import Mostrar_Combatentes as MC 
from criadores_batalha      import Anim_AtkBasico , Anim_Magia , Animacao

# PERSONAGENS
from perso_box              import Esqueleto , Lady_Medusa , Lacaios_Desalmados
from perso_box              import Aliado , Inimigo

# PYGAME
import pygame
from pygame                 import Surface  as Superficie   , QUIT      as SAIR_X   , Color as Cor
from pygame                 import K_LEFT   as ESQUERDA     , K_RIGHT   as DIREITA  , K_UP  as CIMA , K_DOWN as BAIXO , K_RETURN as ENTER, KEYUP as TECLA_APERTADA , KEYDOWN as TECLA_SEGURADA
from pygame.event           import Event

# IMPORTAÇÕES GERAIS
import random


'=== CÓDIGO REAL ==='


class Menu_Batalha(Seleção_Horizontal):
    def __init__( _ , screen : Superficie , primeiro_perso : Personagem ):
        super().__init__( "LUTAR" , "MAGIA" , "FALAR" , "PULAR" , 
                            dimensao_geral = ( screen.get_width()/7 , screen.get_height()/1.3 ) , 
                                espaçamento = 50 , 
                                    base = primeiro_perso.cor_assinatura() )

    @property
    def menu_nome_atual( _ ):
        return _.botao_focado.texto

    @property
    def opcao_traduzida( _ ) -> Combate:
        tt    = _.todos_focos
        todos = ( Combate.Atacar , Combate.Magia , Combate.Falar , Combate.Pular )

        for numero in range(len(tt)):
            if tt[numero]:
                return todos[numero]

    @opcao_traduzida.getter
    def atacar_magia( _ ):
        return _.opcao_traduzida in ( Combate.Atacar , Combate.Magia )

    @opcao_traduzida.getter
    def falar_ou_nao( _ ):
        return _.opcao_traduzida == Combate.Falar

    @opcao_traduzida.getter
    def pular_ou_nao( _ ):
        return _.opcao_traduzida ==  Combate.Pular

    def retornar_animacao( _ , personagens : tuple , inverter = False ) -> Animacao:
        # !HORA DA CENA DE BATALHA!
        if _.atacar_magia:
            res = ( _.opcao_traduzida == Combate.Atacar , _.opcao_traduzida == Combate.Magia )
            if res[0]:
                aliado = personagens[0] ; inimigo = personagens[1]
                especialidade   = aliado if inverter else inimigo
                versão_animacao = Anim_AtkBasico

            elif res[1]:
                especialidade   = None
                versão_animacao = Anim_Magia

            return versão_animacao( *personagens , especialidade ) 

        return None

    def mudar_selecionado( _ , evento : list ):
        if _.botao_focado.verificar_evento( evento )[0] != None:
            for ev in evento:
                if ev.type == TECLA_APERTADA:
                    if ev.key == DIREITA:
                        _.foco += 1
                    elif ev.key == ESQUERDA:
                        _.foco -= 1
        return None

    def selecionar( _ , evento : list ):
        if _.botao_focado.verificar_evento( evento )[1] != None:
            for ev in evento:
                if ev.type == TECLA_APERTADA:
                    return _.opcao_traduzida
        return None

    def __call__( _ , screen : Superficie , eventos : list , perso : Personagem ):
        _.base = perso.cor_assinatura()

        _.mudar_selecionado( eventos )

        resultado = _.selecionar( eventos )

        _.rodar_todos( screen , eventos )

        return resultado

def criar_esqueletos(quantidade = 3):
    return tuple([ Esqueleto() for n in range(quantidade) ])

def criar_lacaios(elites = (False, True, False)) -> tuple:
    return tuple([
        Lacaios_Desalmados(
                random.choice(['arqueiros','brutos','espadachins','lanceiros','soldados']),
                elitezin) 
        for elitezin in elites])

def criar_chefona():
    return (Lady_Medusa(),)

def printar_batalha( screen : Superficie , escolha : MC ):
    escolha( screen )

def forcar_fechamento( batalha : Criar_Batalha , ev : list ):
    if any([resul.type == SAIR_X for resul in ev]):
        for ally in batalha.aliados:
            ally.vida = 0

        return True
    
    return False

def criar_caixa_dialogo( individual : Aliado , escolha : MC ) -> Caixa_Texto:
    CC = individual.dialogo_combate()

    a = Falar( screen , ( CC , batalha , escolha ) )

    return forcar_fechamento( batalha , a )

@Criar_Fase( 'salão' )
def Enfrentar_Inimigos(
    screen :Superficie, 
        info_extra : ...        = None,
            parente : AI        = None,
                eventos:list    = None):
    # INSIRA O CÓDIGO AQUI
    
    batalha : Criar_Batalha     = info_extra[0] # Criar_Batalha(aliados=(...) , inimigos=(...), boss = False)
    opcoes  : Menu_Batalha      = info_extra[1] # Printar_Opções(cor_geral=(int,int,int),opcoes = (str,str,...), _Printar_Opções__CONTAGEM=0)
    armazen : list              = info_extra[2] # [(0, <Combate.Atacar: 1>, 0),(1, <Combate.Falar: 3>, None),(2, <Combate.Magia: 2>, 2)] :.Exemplo
    escolha : MC                = info_extra[3] # BPN([False,0])

    # PRINTAR OS PERSONAGENS NA TELA
    
    printar_batalha( screen , escolha )

    # PRINTAR OS PERSONAGENS NA TELA

    if batalha.vitoria == None:
        escolha.index = 1

        if len(armazen) < 3: 
            n = 1 if escolha.fase_escolha == False else 2

            parente.index = n
        else:
            parente.index = 3

    return batalha.vitoria == None

@Enfrentar_Inimigos.Nova_Fase( 'salão' )
def Escolha_Primaria(
    screen :Superficie, 
        info_extra : ...        = None,
            parente : AI        = None,
                eventos:list    = None):
    
    # INSIRA O CÓDIGO AQUI

    batalha : Criar_Batalha     = info_extra[0] # Criar_Batalha(aliados=(...) , inimigos=(...), boss = False)
    opcoes  : Menu_Batalha      = info_extra[1] # Printar_Opções(cor_geral=(int,int,int),opcoes = (str,str,...), _Printar_Opções__CONTAGEM=0)
    armazen : list              = info_extra[2] # [(0, <Combate.Atacar: 1>, 0),(1, <Combate.Falar: 3>, None),(2, <Combate.Magia: 2>, 2)] :.Exemplo
    escolha : MC                = info_extra[3] # BPN([False,0])

    # PRINTAR OS PERSONAGENS NA TELA
    
    printar_batalha( screen , escolha )

    # PRINTAR OS PERSONAGENS NA TELA

    q = len(armazen) if len(armazen) < len(batalha.aliados) else len(armazen) - 1
    if batalha.aliados[q].estado_atual == Estado.Down:
        armazen.append(( Combate.Pular , len(armazen)  , escolha.posicao_generica )) # morto não age 

    return len(armazen) < 3

@Enfrentar_Inimigos.Adcional( )
def Escolha_Primaria_2(
    screen :Superficie, 
        info_extra : ...        = None,
            parente : AI        = None,
                eventos:list    = None):
    
    # INSIRA O CÓDIGO AQUI

    batalha : Criar_Batalha     = info_extra[0] # Criar_Batalha(aliados=(...) , inimigos=(...), boss = False)
    opcoes  : Menu_Batalha      = info_extra[1] # Printar_Opções(cor_geral=(int,int,int),opcoes = (str,str,...), _Printar_Opções__CONTAGEM=0)
    armazen : list              = info_extra[2] # [(0, <Combate.Atacar: 1>, 0),(1, <Combate.Falar: 3>, None),(2, <Combate.Magia: 2>, 2)] :.Exemplo
    escolha : MC                = info_extra[3] # BPN([False,0])

    # PRINTAR OPCOES NA TELA

    teste_enter = opcoes( screen , eventos , batalha.aliados[len(armazen)] )

    # PRINTAR OPCOES NA TELA

    if teste_enter != None:
        if any([ opcoes.falar_ou_nao , opcoes.pular_ou_nao ]):
            opcao_escolhida  : Combate = opcoes.opcao_traduzida
            adição = ( opcao_escolhida , len(armazen) , escolha.posicao_generica ) # ( Combate , int , int )

            armazen.append( adição )

        escolha.fase_escolha = opcoes.atacar_magia # True / False

    # INSIRA O CÓDIGO AQUI

    return escolha.fase_escolha == False

@Enfrentar_Inimigos.Nova_Fase( 'salão' , ev_tipo= TECLA_APERTADA )
def Escolha_Secundaria(
    screen :Superficie, 
        info_extra : ...        = None,
            parente : AI        = None,
                eventos:list    = None):
    # INSIRA O CÓDIGO AQUI

    batalha : Criar_Batalha     = info_extra[0] # Criar_Batalha(aliados=(...) , inimigos=(...), boss = False)
    opcoes  : Menu_Batalha      = info_extra[1] # Printar_Opções(cor_geral=(int,int,int),opcoes = (str,str,...), _Printar_Opções__CONTAGEM=0)
    armazen : list              = info_extra[2] # [(0, <Combate.Atacar: 1>, 0),(1, <Combate.Falar: 3>, None),(2, <Combate.Magia: 2>, 2)] :.Exemplo
    escolha : MC                = info_extra[3] # BPN([False,0])

    # PRINTAR OS PERSONAGENS NA TELA
    
    printar_batalha( screen , escolha )
    
    # PRINTAR OS PERSONAGENS NA TELA

    for ev in eventos:
        escolha.mudar_selecionado( ev.key )

        if ev.key == ENTER:
            opcao_escolhida  : Combate = opcoes.opcao_traduzida
            adição = ( opcao_escolhida , len(armazen) , escolha.posicao_generica )

            armazen.append( adição )

            escolha.fase_escolha = False

    return escolha.fase_escolha

@Enfrentar_Inimigos.Nova_Fase( 'cena_battle' )
def Battle(
        screen :Superficie, 
            info_extra : ...        = None,
                parente : AI        = None,
                    eventos:list    = None):

    batalha : Criar_Batalha     = info_extra[0] # Criar_Batalha(aliados=(...) , inimigos=(...), boss = False)
    opcoes  : Menu_Batalha      = info_extra[1] # Printar_Opções(cor_geral=(int,int,int),opcoes = (str,str,...), _Printar_Opções__CONTAGEM=0)
    armazen : list              = info_extra[2] # [(0, <Combate.Atacar: 1>, 0),(1, <Combate.Falar: 3>, None),(2, <Combate.Magia: 2>, 2)] :.Exemplo
    escolha : MC                = info_extra[3] # BPN([False,0])

    # RENOMEANDO AS VARIAVEIS
    dec_ali : list = armazen                    # [(Combate.Atacar,0,1),(Combate.Falar,1,None),(Combate.Pular,1,None)]
    # RENOMEANDO AS VARIAVEIS

    for decisao_individual in dec_ali:          # [ Personagem , Personagem , ... ] -> EX: [Caçadora , Esqueleto , Paladino, ...]
        if decisao_individual[0] == Combate.Falar:
            k = criar_caixa_dialogo( batalha.aliados[decisao_individual[1]] , escolha )

            if k:
                return False

            continue

    return armazen != []     

@Enfrentar_Inimigos.Adcional( )
def Battle_2(
        screen :Superficie, 
            info_extra : ...        = None,
                parente : AI        = None,
                    eventos:list    = None):

    batalha : Criar_Batalha     = info_extra[0] # Criar_Batalha(aliados=(...) , inimigos=(...), boss = False)
    opcoes  : Menu_Batalha      = info_extra[1] # Printar_Opções(cor_geral=(int,int,int),opcoes = (str,str,...), _Printar_Opções__CONTAGEM=0)
    armazen : list              = info_extra[2] # [(0, <Combate.Atacar: 1>, 0),(1, <Combate.Falar: 3>, None),(2, <Combate.Magia: 2>, 2)] :.Exemplo
    escolha : MC                = info_extra[3] # BPN([False,0])

    # RENOMEANDO AS VARIAVEIS
    dec_ali : list = armazen                    # [(Combate.Atacar,0,1),(Combate.Falar,1,None),(Combate.Pular,1,None)]
    dec_ini : list = batalha.decisao_inimiga    # [(Combate.Atacar,0,2),(Combate.Atacar,1,1),(Combate.Atacar,2,0)]
    # RENOMEANDO AS VARIAVEIS

    for individual in batalha.fila:             # [ Personagem , Personagem , ... ] -> EX: [Caçadora , Esqueleto , Paladino, ...]
        individual : Personagem

        # PROCESSANDO A AÇÃO

        inverter           : bool = True if individual in batalha.inimigos else False

        index_autor        : int  = batalha.inimigos.index(individual) if inverter else batalha.aliados.index(individual)
        decisao_individual : list = dec_ini[index_autor]               if inverter else dec_ali[index_autor]

        batalha.combate( decisao_individual , inverter = inverter )

        # PROCESSANDO A AÇÃO

    return armazen != [] 

@Enfrentar_Inimigos.Adcional( )
def Battle_3(
        screen :Superficie, 
            info_extra : ...        = None,
                parente : AI        = None,
                    eventos:list    = None):

    batalha : Criar_Batalha     = info_extra[0] # Criar_Batalha(aliados=(...) , inimigos=(...), boss = False)
    opcoes  : Menu_Batalha      = info_extra[1] # Printar_Opções(cor_geral=(int,int,int),opcoes = (str,str,...), _Printar_Opções__CONTAGEM=0)
    armazen : list              = info_extra[2] # [(0, <Combate.Atacar: 1>, 0),(1, <Combate.Falar: 3>, None),(2, <Combate.Magia: 2>, 2)] :.Exemplo
    escolha : MC                = info_extra[3] # BPN([False,0])

    # RENOMEANDO AS VARIAVEIS
    dec_ali : list = armazen                    # [(Combate.Atacar,0,1),(Combate.Falar,1,None),(Combate.Pular,1,None)]
    dec_ini : list = batalha.decisao_inimiga    # [(Combate.Atacar,0,2),(Combate.Atacar,1,1),(Combate.Atacar,2,0)]
    # RENOMEANDO AS VARIAVEIS

    a = {
        Combate.Atacar : 0  ,
        Combate.Magia  : 1  ,
        Combate.Falar  : 2  ,
        Combate.Pular  : 3
    }

    original = opcoes.foco
    # ADICIONANDO A NOVA ANIMAÇÃO PRO "ANIM"
    for individual in batalha.fila:             # [ Personagem , Personagem , ... ] -> EX: [Caçadora , Esqueleto , Paladino, ...]
        individual : Personagem

        # PROCESSANDO A AÇÃO
        inverter           : bool = True if individual in batalha.inimigos else False

        index_autor        : int  = batalha.inimigos.index(individual) if inverter else batalha.aliados.index(individual)
        decisao_individual : list = dec_ini[index_autor]               if inverter else dec_ali[index_autor]

        aliado  : Personagem = batalha.aliados[ decisao_individual[2]] if inverter else batalha.aliados[ decisao_individual[1]]
        inimigo : Personagem = batalha.inimigos[decisao_individual[1]] if inverter else batalha.inimigos[decisao_individual[2]]

        opcoes.foco          = a[decisao_individual[0]]

        nova_anim : Animacao = opcoes.retornar_animacao( (aliado , inimigo) , inverter )
        if nova_anim != None:
            b = Cena_Battle( screen , ( nova_anim , batalha.boss ) ) # os que estiverem running.false não vão rodar

            if forcar_fechamento( batalha , b ):
                parente.ultimo_evento = b

                return False
            
        # ADICIONANDO A NOVA ANIMAÇÃO PRO "ANIM"

    opcoes.foco = original

    # LIMPANDO AS AÇÕES
    armazen.clear()
    # LIMPANDO AS AÇÕES
            
    return armazen == [] 

@Criar_Fase( 'cena_battle' )
def Cena_Battle(
    screen :Superficie, 
        info_extra : ...        = None,
            parente : AI        = None,
                eventos:list    = None):

    animacao : Animacao = info_extra[0]
    boss     : bool     = info_extra[1]

    if animacao.running:
        animacao(screen , boss = boss)

        return True
    else:
        return False

@Criar_Fase( 'salão' )
def Falar(
    screen :Superficie, 
        info_extra : ...        = None,
            parente : AI        = None,
                eventos:list    = None):

    CC      : Caixa_Texto    = info_extra[0]
    batalha : Criar_Batalha  = info_extra[1]
    printar : MC             = info_extra[2]
    
    if CC.rodando:
        CC( screen )

        printar_batalha( screen , printar )

    return CC.rodando

@Falar.Fase_Auxiliar( tipo_evento= TECLA_SEGURADA )
def Brilhar_Caixa(
    screen :Superficie, 
        info_extra : ...        = None,
            parente : AI        = None,
                eventos:list    = None):

    CC      : Caixa_Texto    = info_extra[0]
    batalha : Criar_Batalha  = info_extra[1]
    printar : MC             = info_extra[2]

    for event in eventos:
        event : Event

        if event.key == DIREITA:
            CC.alt[2] = True
            
        if event.key == ESQUERDA:
            CC.alt[1] = True
        
        if event.key == ENTER:
            CC.alt[0] = True

@Falar.Fase_Auxiliar( tipo_evento= TECLA_APERTADA )
def Mover_Caixa(
    screen :Superficie, 
        info_extra : ...        = None,
            parente : AI        = None,
                eventos:list    = None):
    
    CC      : Caixa_Texto    = info_extra[0]
    batalha : Criar_Batalha  = info_extra[1]
    printar : MC             = info_extra[2]

    for event in eventos:
        event : Event

        if event.key == DIREITA:
            CC.index += 1
            
        if event.key == ESQUERDA:
            CC.index -= 1

        if event.key == ENTER:
            CC.rodando = False

        CC.resetar_cores()


'=== TESTES ==='


if __name__ == "__main__":
    from   pygame.display     import set_mode as definir_janela , set_caption as definir_titulo
    import pygame
    from perso_box import Paladino,Ladino,Suporte,Caçadora,Maga

    from criadores_batalha import Mostrar_Combatentes as PC

    # pygame setup
    pygame.init()
    

    screen = definir_janela((1280, 720))
    definir_titulo("IntroBattle")
    

    aliados     = (Suporte(),Paladino(),Maga()) 
    inimigos    = criar_esqueletos()
    
    batalha     = Criar_Batalha(aliados,inimigos)
    opcoes      = Menu_Batalha( screen , aliados[0] )

    batalha.boss= False

    armazen     = []
    escolher    = PC( aliados , inimigos , batalha.boss )

    a = Enfrentar_Inimigos( screen,
                                (batalha,
                                        opcoes,
                                                armazen, 
                                                        escolher))

    'Falar( screen , ( aliados[1].dialogo_combate() , batalha , escolher ))'

    print(a)
    pygame.quit()
    
