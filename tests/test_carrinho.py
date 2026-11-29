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

def test_calcular_total_sem_cupom_retorna_subtotal():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Monitor", 1000.0, 1)

    assert carrinho.calcular_total() == 1000.0


def test_aplicar_cupom_valido_reduz_valor_total():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Monitor", 1000.0, 1)
    carrinho.aplicar_cupom("DESCONTO10")

    assert carrinho.calcular_total() == 900.0


def test_aplicar_cupom_inexistente_lanca_erro():
    carrinho = CarrinhoCompras()
    with pytest.raises(ValueError, match="Cupom inválido"):
        carrinho.aplicar_cupom("INVALIDO50")


def test_remover_item_atualiza_subtotal():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Mouse", 100.0, 1)
    carrinho.adicionar_item("Teclado", 200.0, 1)
    carrinho.remover_item("Mouse")

    assert carrinho.calcular_subtotal() == 200.0


def test_remover_item_inexistente_lanca_erro():
    carrinho = CarrinhoCompras()
    with pytest.raises(ValueError, match="não encontrado"):
        carrinho.remover_item("Headset")