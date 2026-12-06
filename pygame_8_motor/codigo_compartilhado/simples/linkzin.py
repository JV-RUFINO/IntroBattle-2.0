from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
caminho.append( str( arquivo.parents[1] ) )


from os import path , getcwd


" === CÓDIGO REAL === "


def Linkzin(*path_pasta, act_dir = False) -> str: # criar um link igual o Windows Explorer faz
    " Linkzin( 'um' , 'dois' , 'quatro' ) -> 'um\dois\quatro' "
    
    if act_dir:
        current_dir = path.split( getcwd() )
        path_pasta = current_dir + path_pasta
    
    return path.join(*path_pasta)


" === TESTE === "


if __name__ == '__main__':
    ...