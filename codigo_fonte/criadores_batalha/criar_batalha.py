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


if __name__ == "__main__":
    from pathlib import Path as Caminhozão
    A = Caminhozão(__file__)
    a = ADC_caminhos( foco_dir= str( A.parents[1].name ))


# ESSENCIAIS
from motor_exterior    import Estado , Combate 
from motor_exterior    import Personagem

# PERSONAGENS
from perso_box         import Aliado , Inimigo

# IMPORTAÇÕES GERAIS
from dataclasses       import dataclass
from random            import randint


'=== CÓDIGO REAL ==='


@dataclass
class Criar_Batalha:
    aliados     : tuple[Aliado]  # sempre 3
    inimigos    : tuple[Inimigo] # 3 se boss for normal, 1 se for boss
    boss        : bool  = False

    @staticmethod
    def tamanho_normal(  ):
        return (80,80)

    @staticmethod
    def tamanho_chafe(  ):
        return (111,207)#(185,345)
    
    @property
    def posicao_combate( _ ): # usados para printar as imagens dos aliados e inimigos na tela
        if _.boss:
            return (((300,200),(600,400),(900,200)),        # aliados
                        ((600,200)))                        # CHEFE
        
        return (((300,200),(200,300),(300,400)),            # aliados
                        ((900,200),(1000,300),(900,400)))   # inimigos
    
    @property
    def vitoria( _ ) -> bool:
        if all([aliado.vida  <= 0 for aliado  in _.aliados ]):
            return False
        if all([inimigo.vida <= 0 for inimigo in _.inimigos]):
            return True

        return None

    @property
    def fila( _ ):
        resultado_semi = sorted(
                        [(int(aliado.VELOCIDADE)  , hash(aliado))  for aliado  in _.aliados  if aliado.vida  > 0 ] +
                        [(int(inimigo.VELOCIDADE) , hash(inimigo)) for inimigo in _.inimigos if inimigo.vida > 0 ]
                    , reverse= True)

        resultado = []
        for rrr in resultado_semi:
            for rrr2 in filter(lambda x: rrr[1] == hash(x),[*_.aliados + _.inimigos]):
                resultado.append(rrr2)

        return resultado

    @property
    def decisao_inimiga( _ ):
        return [(escolha[1],escolha[0],randint(0,2)) for escolha in enumerate(
                        [Combate.Atacar if inimigo.estado_atual != Estado.Down else Combate.Pular for inimigo in _.inimigos])]
        
        
    def combate( _ , acao: tuple , inverter = False ):
        'Esta função não comporta Combate.Falar'
        'acao = (Combate , int , int) // EX: (Combate.Magia , 1 , 1),' 
        cbt : Combate = acao[0]

        autor : Personagem = _.aliados[acao[1]]  if inverter == False else _.inimigos[acao[1]]
        alvo  : Personagem = _.inimigos[acao[2]] if inverter == False else _.aliados[acao[2]]

        resultado = None
        if cbt != Combate.Pular:
            acoes = [ autor.ataque_basico , autor.magia ]

            resultado = acoes[(Combate.Atacar,Combate.Magia).index(cbt)](alvo)

        return resultado


'=== TESTES ==='


if __name__ == "__main__":
    from perso_box  import Caçadora , Paladino , Ladino , Maga , Suporte 
    from perso_box  import Esqueleto
    A = Criar_Batalha((Caçadora(),Ladino(),Maga()),(Esqueleto(),Esqueleto(),Esqueleto()))
    
    print(A.inimigos[0].vida)

    A.aliados[2].magia(A.inimigos[0])

    print(A.vitoria)

    print(A.aliados[2])
    print(A.inimigos[0].vida)
    