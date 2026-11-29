import pytest
from src.carrinho import CarrinhoCompras


def test_adicionar_item_e_calcular_subtotal():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Teclado Mecânico", 250.0, 2)

    assert carrinho.calcular_subtotal() == 500.0


def test_nao_deve_aceitar_nome_vazio():
    carrinho = CarrinhoCompras()
    with pytest.raises(ValueError, match="nome"):
        carrinho.adicionar_item("   ", 50.0, 1)


def test_nao_deve_aceitar_preco_zero_ou_negativo():
    carrinho = CarrinhoCompras()
    with pytest.raises(ValueError, match="preço"):
        carrinho.adicionar_item("Mouse", -10.0, 1)


def test_nao_deve_aceitar_quantidade_invalida():
    carrinho = CarrinhoCompras()
    with pytest.raises(ValueError, match="quantidade"):
        carrinho.adicionar_item("Mouse", 80.0, 0)