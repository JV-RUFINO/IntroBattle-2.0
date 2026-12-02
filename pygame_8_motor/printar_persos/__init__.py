from __future__ import annotations

from sys import path as caminho
from pathlib import Path as Caminhozão

arquivo = Caminhozão(__file__).resolve()
parente , raiz = arquivo.parent, arquivo.parents[1]
caminho.append(str(raiz))

try:
    from printar_singular       import Printar_Singular
    from printar_conjunto       import Printar_Conjunto
    from printar_macro          import Printar_Macro
    from printar_geral          import Printar_Geral
except ModuleNotFoundError:
    from .printar_singular      import Printar_Singular
    from .printar_conjunto      import Printar_Conjunto
    from .printar_macro         import Printar_Macro
    from .printar_geral         import Printar_Geral