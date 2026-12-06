

" === CÓDIGO REAL === "


def ADC_caminhos( *excluir_dirs : tuple[str] , incluir_pycache = False ) -> list:
    'excluir_dirs    = os diretorios que contenham um desses nomes será excluido da lista'
    'incluir_pycache = define se o __pycache__ será excluido ou não da lista'
    from pathlib import Path as Caminhozão
    from sys     import path as caminho
    from os.path import join as juntar_caminhos

    # VERSÃO ORIGINAL : caminho.append(str(Caminhozão(__file__).resolve().parents[1]))
    # ALT: [c.resolve() for c in Caminhozão().glob(path.join("**")) if c.is_dir() and '__pycache__' not in str(c)]
    for caminhozinho in Caminhozão().glob(juntar_caminhos("**")):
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

def ADC_caminhos_simples() -> list:
    from sys        import path     as caminho
    from pathlib    import Path     as Caminhozão

    arquivo = str( Caminhozão(__file__).resolve().parents[1] )
    try:
        for temporario in caminho:
            caminho.remove( arquivo )
    except ValueError:
        caminho.append( arquivo )

    return caminho


" === TESTE === "


if __name__ == "__main__":
    from os.path import join as juntar_caminhos
    a = ADC_caminhos("ambiente_virtual" , "banco_dados" , "documentação" , "fonte_jogo" , ".git" , juntar_caminhos("pygame_8_motor",'amb_virtu'))

    print(a)