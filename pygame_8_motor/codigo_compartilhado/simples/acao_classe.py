
try:
    from repetidor                         import repetidor_de_func
except ModuleNotFoundError:
    from .repetidor                        import repetidor_de_func


" === CÓDIGO REAL === "


@repetidor_de_func( hablitar_func = False )
def acao_classe( classe , *args , **kwargs ):
    funcao_expecifica = eval( 'classe' + '.' + args[0] )

    funcao_expecifica( args[1] )


" === TESTE === "


if __name__ == '__main__':
    class A:
        def __init__( self , nome ):
            self.nome = nome

        def printar_nome( self , extra ):
            print( self.nome + ' ' + extra )

    acao_classe( [ A('A') , A('B') , A('C') ] ,'printar_nome' , 'extra' )
