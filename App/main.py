from produto import Produto
from estoqueservice import EstoqueService


estoque = EstoqueService()

# Cadastro
p1 = Produto("Mouse Gamer", 150.00, 10)
p2 = Produto("Teclado Mecânico", 350.00, 5)
p3 = Produto("Monitor 24", 900.00, 2)
p4 = Produto("Headset", 250.00, 8)

estoque.adicionar_produto(p1)
estoque.adicionar_produto(p2)
estoque.adicionar_produto(p3)
estoque.adicionar_produto(p4)

print("\n=== LISTA INICIAL ===")
estoque.listar_produtos()


print("\n=== BUSCA POR NOME ===")
estoque.buscar_produto_por_nome("Monitor 24")


print("\n=== BUSCA POR ID ===")
produto = estoque.buscar_produto_por_id(2)

if produto:
    produto.exibir_dados()


print("\n=== ATUALIZAR PREÇO ===")
estoque.atualizar_preco(1, 199.99)
estoque.buscar_produto_por_id(1).exibir_dados()


print("\n=== ATUALIZAR QUANTIDADE ===")
estoque.atualizar_quantidade(2, 20)
estoque.buscar_produto_por_id(2).exibir_dados()


print("\n=== ENTRADA DE ESTOQUE ===")
estoque.entrada_estoque(3, 10)
estoque.buscar_produto_por_id(3).exibir_dados()


print("\n=== SAÍDA DE ESTOQUE ===")
estoque.saida_estoque(4, 3)
estoque.buscar_produto_por_id(4).exibir_dados()


print("\n=== RELATÓRIOS ===")

mais_caro = estoque.produto_mais_caro()
print(f"Mais caro: {mais_caro.nome} - R${mais_caro.preco:.2f}")

mais_barato = estoque.produto_mais_barato()
print(f"Mais barato: {mais_barato.nome} - R${mais_barato.preco:.2f}")

print(f"Valor total do estoque: R${estoque.valor_total_estoque():.2f}")


print("\n=== REMOVER PRODUTO ===")
estoque.remover_produto(2)

estoque.listar_produtos()
