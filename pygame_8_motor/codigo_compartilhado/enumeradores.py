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


from enum import Enum, auto


" === CÓDIGO REAL === "


class Perso(Enum):
    Paladino = auto()
    Caçadora = auto()
    Suporte  = auto()
    Ladino   = auto()
    Maga     = auto()


class Stat(Enum):
    VELOCIDADE  = auto()
    ATAQUE      = auto()
    DEFESA      = auto()
    CARGA       = auto()
    VIDA        = auto()

class Magi(Enum):
    Fogo        = auto()
    Fumaça      = auto()
    Agua        = auto()
    Vento       = auto()

class Condicao(Enum):
    Buffado     = auto()
    Nerfado     = auto()
    Estavel     = auto()

class Estado(Enum):
    Idle        = auto()
    Escolhivel  = auto()
    Selecionada = auto()
    Down        = auto()

class Combate(Enum):
    Atacar      = auto()
    Magia       = auto()
    Falar       = auto()
    Pular       = auto()
