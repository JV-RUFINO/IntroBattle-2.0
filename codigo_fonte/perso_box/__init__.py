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


ADC_caminhos_simples()


try:
    # ABSTRATOS
    from abstratos.aliado                   import Aliado
    from abstratos.inimigo                  import Inimigo

    # MAGIAS
    from magias.BolaDeFogo                  import BolaDeFogo
    from magias.Ventania                    import Ventania
    from magias.Fumaca                      import Fumaça
    from magias.JadoDAgua                   import JatoDAgua

    # STATUS
    from status                             import Vida
    from status                             import Ataque
    from status                             import Velocidade
    from status                             import Defesa
    from status                             import Carga

    # PRINCIPAL
    from principal.ally.Caçadora            import Caçadora
    from principal.ally.Ladino              import Ladino
    from principal.ally.Maga                import Maga
    from principal.ally.Paladino            import Paladino
    from principal.ally.Suporte             import Suporte

    from principal.enny.Esqueleto           import Esqueleto
    from principal.enny.Lady_Medusa         import Lady_Medusa
    from principal.enny.Lacaios_Desalmados  import Lacaios_Desalmados
except ModuleNotFoundError:
    # ABSTRATOS
    from .abstratos.aliado                  import Aliado
    from .abstratos.inimigo                 import Inimigo

    # MAGIAS
    from .magias.BolaDeFogo                 import BolaDeFogo
    from .magias.Ventania                   import Ventania
    from .magias.Fumaca                     import Fumaça
    from .magias.JadoDAgua                  import JatoDAgua

    # STATUS
    from .status                            import Vida
    from .status                            import Ataque
    from .status                            import Velocidade
    from .status                            import Defesa
    from .status                            import Carga

    # PRINCIPAL
    from .principal.ally.Caçadora           import Caçadora
    from .principal.ally.Ladino             import Ladino
    from .principal.ally.Maga               import Maga
    from .principal.ally.Paladino           import Paladino
    from .principal.ally.Suporte            import Suporte

    from .principal.enny.Esqueleto          import Esqueleto
    from .principal.enny.Lady_Medusa        import Lady_Medusa
    from .principal.enny.Lacaios_Desalmados import Lacaios_Desalmados

if __name__ == "__main__":
    a= Suporte()