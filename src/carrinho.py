from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    nome: str
    preco: float
    quantidade: int = 1

    def __post_init__(self) -> None:
        if not self.nome or not self.nome.strip():
            raise ValueError("O nome do item não pode ser vazio.")
        if self.preco <= 0:
            raise ValueError("O preço do item deve ser maior que zero.")
        if isinstance(self.quantidade, bool) or not isinstance(self.quantidade, int) or self.quantidade <= 0:
            raise ValueError("A quantidade deve ser um inteiro maior que zero.")

    @property
    def subtotal(self) -> float:
        return round(self.preco * self.quantidade, 2)


class CarrinhoCompras:
    def __init__(self) -> None:
        self._itens: list[Item] = []

    def adicionar_item(self, nome: str, preco: float, quantidade: int = 1) -> None:
        self._itens.append(Item(nome=nome.strip(), preco=preco, quantidade=quantidade))

    def calcular_subtotal(self) -> float:
        return round(sum(item.subtotal for item in self._itens), 2)