from __future__ import annotations

from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
if str( arquivo.parents[1] ) not in caminho:
    caminho.append( str( arquivo.parents[1] ) )

from codigo_compartilhado   import Estado, Combate , Imagem_Opcoes , Linkzin 
from pygame.image           import load as carregar_imagem
from json                   import load as carregar_json

from os                     import listdir as listar_diretorio , path , stat
from os                     import path , X_OK , getcwd , access
'from codigo_compartilhado import Etiquetas'

from enum import auto, Enum

class Etiquetas(Enum):
    ARQUIVO             = auto()
    PASTA               = auto()
    NÃO_IDENTIFICADO    = auto()
    IDENTIFICADO        = auto()

def Varredura_Arquivo(caminho: str) ->  int:
    return stat(caminho).st_size

def Varredura_Pasta(caminho: str) -> list:           
    conteúdo = listar_diretorio( path.realpath(caminho) )
    
    return conteúdo

def Verificar_Rapido(*CDAsimples: str) -> list: #  versão bruta da "Verificar Entidade"
    caminho = Linkzin(*CDAsimples)
    conteudo = [ Etiquetas.NÃO_IDENTIFICADO , None ]
    
    if access(caminho, X_OK): # verifica se conseguiu acessar o arquivo
        conteudo = [ path.isdir(caminho), path.isfile(caminho) ]
            
    return conteudo

def Verificar_Entidade(*CDA: str, getcwd = False, com_conteudo = True) -> list: # procura o elemento e vê se é um arquivo ou diretorio
    " Verificar_Entidade( 'um\dois\quatro' ) -> [ Etiquetas.PASTA/ARQUIVO , ... ] "

    resultado = []
    
    caminho = Linkzin(*CDA) if getcwd == False else Linkzin(*CDA, act_dir = True)
    resposta = Verificar_Rapido(caminho) # ex: [True,False] ou [False , False]
    
    if resposta != [ Etiquetas.NÃO_IDENTIFICADO , None ]:
        resultado.append(Etiquetas.PASTA if resposta[0] == True else Etiquetas.ARQUIVO)
        
        if com_conteudo:
            modulos = (Varredura_Pasta,Varredura_Arquivo)
            resultado.append( modulos[resposta.index(True)](caminho = caminho) )
    else:
        resultado.append(resposta)
        
    return resultado

def Procura_Link(endereço : str ) -> list:
    verificação = Verificar_Entidade( *endereço , com_conteudo = False )[0]

    if verificação != [ Etiquetas.NÃO_IDENTIFICADO , None ]:
        endereço = path.realpath(endereço)
        
    return [endereço,verificação]

class Perso_Imagens:
    def __init__( _ , *caminho_imagens : tuple[str] , linkzin : bool = True ) -> None:
        '* cria um objeto de imagens do personagem, com base no arquivo JSON de caminho_imagens'
        _.caminho_imagens = caminho_imagens
        

        caminho : str = Linkzin( *caminho_imagens , act_dir=True ) if linkzin else caminho_imagens[0]

        path          = _.retorna_path( ( caminho , ) )

        _.imagens     = _.adc_img( *path , lista_imagens = [] )

        '''if mesclar:
            for estado in Estado:
                caminho_fornecido = _.retorna_path( ( estado.name.lower() , ) )
                _.adc_img( caminho_fornecido , estado )'''

    @staticmethod
    def retorna_path( caminho_roteiro : tuple[str] , caminho_desejado : tuple[str] ) -> list:
        '* retorna uma lista de caminhos para as imagens do personagem, com base no arquivo JSON de caminho_imagens'
        with open( Linkzin( *caminho_roteiro , act_dir=True ) , 'r' ) as status:
            resultado = carregar_json(status)

            cc               : tuple[str] = tuple(resultado[0]) # Exemplo : ( 'banco_dados' , 'Personagens' )
            tipo_imagem      : str        = resultado[1]        # Exemplo : '.png'
            conjunto_imagens : dict       = resultado[2]        # Exemplo : {"aliado": { "paladino": ["down" , "idle", ...]}}

        backup = caminho_desejado
        for caminho in caminho_desejado:
            conjunto_imagens = conjunto_imagens[caminho] 
        # Exemplo : ["down" , "idle", ...]

        for numero in range(len(conjunto_imagens)):
            conjunto_imagens[numero] = Linkzin( *cc , *backup , conjunto_imagens[numero] + tipo_imagem , act_dir = True )
        # ['...\\Exemplo\\banco_dados\\Personagens\\aliados\\paladino\\down.png', 
        #       '...\\Exemplo\\banco_dados\\Personagens\\aliados\\paladino\\escolhivel.png', 
        #           '...\\Exemplo\\banco_dados\\Personagens\\aliados\\paladino\\idle.png', 
        #               '...\\Exemplo\\banco_dados\\Personagens\\aliados\\paladino\\selecionada.png']

        return [Caminhozão(img) for img in conjunto_imagens]
        # [WindowsPath('Exemplo/banco_dados/Personagens/aliados/paladino/down.png'), 
        #       WindowsPath('Exemplo/banco_dados/Personagens/aliados/paladino/escolhivel.png'), 
        #               WindowsPath('Exemplo/banco_dados/Personagens/aliados/paladino/idle.png'), 
        #                       WindowsPath('Exemplo/banco_dados/Personagens/aliados/paladino/selecionada.png')]

    @staticmethod
    def retorna_path_arquivo( caminho_roteiro : tuple[str] ) -> Caminhozão:
        return listar_diretorio( Linkzin( *caminho_roteiro , act_dir=True ) )[0]

    @staticmethod
    def adc_img( *caminho_fornecido : tuple[Caminhozão | str] , lista_imagens : list ) -> list[Imagem_Opcoes]:
        '* adciona uma quantidade n de imagem para a lista, com base no caminho fornecido'

        for img in caminho_fornecido:
            img: Caminhozão

            if type(img) == Caminhozão and img.exists():
                img = str(img)
            
            lista_imagens.append( Imagem_Opcoes( carregar_imagem( img ) ) )
            # Exemplo : [ Imagem_Opcoes( ... ) ]

        return lista_imagens
        # Exemplo : [
        #   Imagem_Opcoes( ... ), 
        #       Imagem_Opcoes( ... ), 
        #               Imagem_Opcoes( ... ), 
        #                       Imagem_Opcoes( ... )]

if __name__ == '__main__':
    a = Perso_Imagens.retorna_path( caminho_roteiro=("roteiro" , "caminho_imagens.json") , caminho_desejado=("aliados" , 'paladino' ) )

    c = Perso_Imagens.retorna_path_arquivo( (str(a[0].parent),) )

    b = Perso_Imagens.adc_img( *a , lista_imagens = [] )
    '''a = Perso_Imagens.adc_img(  Linkzin('banco_dados' , 'Personagens' , 'aliados' , 'paladino' , 'down.png' , act_dir=True) ,lista_imagens = [] )

    print(a)'''
    'print(b)'
    print(c)

    a = Verificar_Entidade( "banco_dados" , "Personagens" , "aliados" , "hunter" )

    print(a)

    b = Procura_Link(  Linkzin( "banco_dados" , "Personagens" , "aliados" , "hunter" , act_dir=True) )
    print(b)