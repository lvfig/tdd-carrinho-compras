class CarrinhoCompras:
    def __init__(self) -> None:
        self._itens: list[dict] = []

    def adicionar_item(self, nome: str, preco: float, quantidade: int = 1) -> None:
        self._itens.append({
            "nome": nome,
            "preco": preco,
            "quantidade": quantidade,
        })

    def calcular_subtotal(self) -> float:
        return round(
            sum(item["preco"] * item["quantidade"] for item in self._itens), 2
        )