from src.carrinho import CarrinhoCompras

def test_adicionar_item_e_calcular_subtotal():
    carrinho = CarrinhoCompras()
    carrinho.adicionar_item("Teclado Mecânico", 250.0, 2)

    assert carrinho.calcular_subtotal() == 500.0