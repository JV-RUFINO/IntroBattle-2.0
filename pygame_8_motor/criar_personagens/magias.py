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


# EXTERIOR
from codigo_compartilhado       import Linkzin          # linkzin
from codigo_compartilhado       import Magi             # etiquetas
from codigo_compartilhado       import porcao_imagens   # spritesheet
from codigo_compartilhado       import Projetil         # projetil

# PYGAME 
from pygame                     import image , Surface          

# IMPORTAÇÕES GERAIS
from abc                        import ABC , abstractmethod 
from os                         import getcwd


'=== CÓDIGO REAL ==='


class Magias(ABC):
    def __init__( _ ):
        _.caminho : str     = Linkzin(getcwd(),'banco_dados','Icones','Magias')
        _.imagem  : Surface = image.load
        _.__dano  : int     = 0

        _.nome    : str     = ""

    @staticmethod
    def TIPO( ) -> Magi:
        ...

    @staticmethod
    @abstractmethod
    def dano_magia( STATUS ):
        ...

    @staticmethod
    @abstractmethod
    def aplicar_efeitos( autor , alvo ):
        ...
        
    @property
    @abstractmethod
    def dano( _ ) -> int:
        return _.__dano
    
    @dano.setter
    def definir_dano( _ , novo: int):
        _.__dano = novo

    @property
    @abstractmethod
    def coordenadas_imagem( _ ) -> set:
        ...

    @abstractmethod
    def mostrar_animacao( _ , coordenadas: tuple) -> Projetil:
        return Projetil(coordenadas , porcao_imagens( _.imagem, _.coordenadas_imagem , -1))


'=== TESTES ==='


if __name__ == "__main__":
    for a in range(1,5+1):
        print(a)