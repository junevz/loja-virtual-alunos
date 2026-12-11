"""Testes "que não testam": exercício da Aula 05.

Todos passam. Prove, alterando o código para uma versão errada, que
eles não protegem nada. Depois reescreva cada um.
"""

import pytest

from carrinho import Carrinho
from descontos.cupom import aplica_cupom
from erros import CupomInvalido, PesoInvalido
from frete import calcula_frete


@pytest.mark.parametrize(
    ("valor", "codigo", "esperado"),
    [
        (100, "PROMO10", 90.0),
        (100, "BEMVINDO5", 95.0),
        (19.99, "PROMO10", 17.99),  # 17.991 arredonda para 17.99
    ],
)
def test_aplica_cupom_desconta_o_percentual_do_cupom(valor, codigo, esperado):
    assert aplica_cupom(valor, codigo) == esperado


@pytest.mark.parametrize("codigo", ["XYZ", ""])
def test_cupom_inexistente_lanca_cupom_invalido(codigo):
    with pytest.raises(CupomInvalido, match="inexistente"):
        aplica_cupom(100, codigo)


@pytest.mark.parametrize(
    ("total", "peso", "esperado"),
    [
        (200, 3, 0.0),  # acima do limite: grátis
        (150, 3, 0.0),  # exatamente no limite: grátis
        (149.99, 3, 7.5),  # um centavo abaixo: paga 3 kg x R$ 2,50
        (100, 0, 0.0),  # peso zero não gera frete
    ],
)
def test_frete_gratis_a_partir_de_150_e_tarifa_por_kg_abaixo(total, peso, esperado):
    assert calcula_frete(total=total, peso=peso) == esperado


def test_frete_com_peso_negativo_lanca_peso_invalido():
    with pytest.raises(PesoInvalido):
        calcula_frete(total=100, peso=-1)


def test_total_carrinho_multiplica_preco_pela_quantidade():
    # Arrange
    carrinho = Carrinho()
    carrinho.adicionar("caneca", preco=30.0, quantidade=2)

    # Act
    total = carrinho.total()

    # Assert
    assert total == 60.0
