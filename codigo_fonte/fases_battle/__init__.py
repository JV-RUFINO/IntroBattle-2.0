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

from pathlib import Path as Caminhozão
A = Caminhozão(__file__)
a = ADC_caminhos( foco_dir= str( A.parents[1].name ))


try:
    from menu_inicial       import Menu_Inicial , Criar_Menu_inicial
    from seleção_perso      import Selecionar_Personagens , criar_persos
    from contra_inimigos    import Enfrentar_Inimigos , Menu_Batalha , criar_chefona , criar_esqueletos , criar_lacaios
    from conclusao          import Conclusao
except ModuleNotFoundError:
    from .menu_inicial       import Menu_Inicial , Criar_Menu_inicial
    from .seleção_perso      import Selecionar_Personagens , criar_persos
    from .contra_inimigos    import Enfrentar_Inimigos , Menu_Batalha , criar_chefona , criar_esqueletos , criar_lacaios
    from .conclusao          import Conclusao