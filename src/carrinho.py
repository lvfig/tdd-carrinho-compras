"""Módulo de carrinho de compras com regras de validação e cupons de desconto.

Implementa as entidades principais para gerenciamento de itens, cálculo de
subtotal/total e aplicação de cupons promocionais.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    """Representa um item imutável adicionado ao carrinho de compras.

    Attributes:
        nome: Nome descritivo do produto.
        preco: Preço unitário do produto (deve ser maior que zero).
        quantidade: Quantidade inteira positiva de unidades.
    """

    nome: str
    preco: float
    quantidade: int = 1

    def __post_init__(self) -> None:
        """Valida os invariantes de domínio no momento da instanciação.

        Raises:
            ValueError: Se o nome estiver vazio, o preço for menor ou igual a zero
                ou a quantidade não for um inteiro positivo.
        """
        if not self.nome or not self.nome.strip():
            raise ValueError("O nome do item não pode ser vazio.")
        if self.preco <= 0:
            raise ValueError("O preço do item deve ser maior que zero.")
        if isinstance(self.quantidade, bool) or not isinstance(self.quantidade, int) or self.quantidade <= 0:
            raise ValueError("A quantidade deve ser um inteiro maior que zero.")

    @property
    def subtotal(self) -> float:
        """Calcula o subtotal do item arredondado para duas casas decimais.

        Returns:
            Valor resultante de `preco * quantidade`.
        """
        return round(self.preco * self.quantidade, 2)


class CarrinhoCompras:
    """Gerencia itens de compra, validações e aplicação de cupons de desconto.

    Attributes:
        CUPONS_DISPONIVEIS: Mapeamento de códigos promocionais para o percentual
            de desconto (entre 0.0 e 1.0).
    """

    CUPONS_DISPONIVEIS: dict[str, float] = {
        "DESCONTO10": 0.10,
        "DESCONTO20": 0.20,
    }

    def __init__(self) -> None:
        """Inicializa um carrinho vazio e sem cupom aplicado."""
        self._itens: list[Item] = []
        self._desconto_percentual: float = 0.0

    @property
    def itens(self) -> list[Item]:
        """Retorna uma cópia da lista de itens do carrinho."""
        return list(self._itens)

    def adicionar_item(self, nome: str, preco: float, quantidade: int = 1) -> None:
        """Adiciona um novo item validado ao carrinho.

        Args:
            nome: Nome do produto.
            preco: Preço unitário em reais.
            quantidade: Número de unidades (padrão é 1).

        Raises:
            ValueError: Propagado pela validação da classe `Item`.
        """
        item = Item(nome=nome.strip(), preco=preco, quantidade=quantidade)
        self._itens.append(item)

    def remover_item(self, nome: str) -> None:
        """Remove a primeira ocorrência de um item pelo nome.

        Args:
            nome: Nome exato do item a ser removido.

        Raises:
            ValueError: Caso não exista item com o nome informado no carrinho.
        """
        for indice, item in enumerate(self._itens):
            if item.nome == nome:
                self._itens.pop(indice)
                return
        raise ValueError(f"Item '{nome}' não encontrado no carrinho.")

    def aplicar_cupom(self, codigo: str) -> None:
        """Aplica um cupom promocional válido ao carrinho.

        Args:
            codigo: Código do cupom (insensível a maiúsculas/minúsculas).

        Raises:
            ValueError: Se o código não constar em `CUPONS_DISPONIVEIS`.
        """
        codigo_normalizado = codigo.strip().upper()
        if codigo_normalizado not in self.CUPONS_DISPONIVEIS:
            raise ValueError(f"Cupom inválido: '{codigo}'.")
        self._desconto_percentual = self.CUPONS_DISPONIVEIS[codigo_normalizado]

    def calcular_subtotal(self) -> float:
        """Soma o subtotal de todos os itens sem considerar descontos.

        Returns:
            Valor bruto acumulado do carrinho.
        """
        return round(sum(item.subtotal for item in self._itens), 2)

    def calcular_total(self) -> float:
        """Calcula o valor final aplicando o percentual de desconto ativo.

        Returns:
            Valor líquido a pagar, arredondado para duas casas decimais.
        """
        subtotal = self.calcular_subtotal()
        fator = 1.0 - self._desconto_percentual
        return round(subtotal * fator, 2)