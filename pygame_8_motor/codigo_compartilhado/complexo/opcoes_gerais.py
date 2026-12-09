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

# IMPORTAÇOES GERAIS
from abc             import ABC , abstractmethod


"=== CÓDIGO REAL ==="


class Opcoes_Geral(ABC):
    def __init__( _ , original : ...):
        _.original      = original
        _.moldavel      = _.original_reproduzida

        _.alternativo   = False

    @property
    @abstractmethod
    def original_reproduzida( _ ) -> ...:
        ...

    @abstractmethod
    def resetar( _ ):
        ...

    def __call__( _ ):
        ...

    def __repr__( _ ) -> str:
        return f"{type(_).__name__}( original = {_.original} , moldavel = {_.moldavel} , alternativo = {_.alternativo} )"


"=== TESTES ==="


if __name__ == "__main__":
    ...

    
      
