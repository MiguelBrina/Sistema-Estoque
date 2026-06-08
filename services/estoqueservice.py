from produto import Produto

class EstoqueService:

    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, p):

        

        if not isinstance(p , Produto):
            
            raise ValueError("produto inválido")
        
        self.produtos.append(p)

    def listar_produtos(self):
        if not self.produtos:
            print("lista vazia. ")
            return


        print(" PRODUTOS: ")

        for produto in self.produtos:

            print(f"#ID:{produto.id} - {produto.nome} | R$ {produto.preco:.2f} quantidade: {produto.quantidade}")
    
    def buscar_produto_por_nome(self, n):
        
        if not self.produtos:
            print("nenhum produto cadastrado. ")
            return

        for produto in self.produtos:

            if produto.nome.lower() == n.lower():
                print("produto encontrado com sucesso!! ")
                produto.exibir_dados()
                return produto
                
        return None       


    def buscar_produto_por_id(self, id):
        
        
        if not self.produtos:
            print("nenhum produto cadastrado. ")
            return

        for produto in self.produtos:

            if produto.id == id:
                return produto

        return None

    def atualizar_preco(self, id, p):

        busca = self.buscar_produto_por_id(id) 
        if not isinstance(p , (float, int)):
            raise ValueError("preço inválido ")

        if busca:

            busca.preco = p

        else: return None

    def atualizar_quantidade(self, id, nova_quantidade):

        busca = self.buscar_produto_por_id(id) 

        if not isinstance(nova_quantidade ,  int):
            raise ValueError("quantidade inválida ")

        if busca:

            busca.quantidade  =  nova_quantidade 

        else: return None

    def remover_produto(self, id):

        busca = self.buscar_produto_por_id(id) 
        if busca:
            self.produtos.remove(busca)


    #region relatórios
    def produto_mais_caro(self):
        
        mais_caro = self.produtos[0]
        for produto in self.produtos:
            if produto.preco > mais_caro.preco:
                mais_caro = produto
        return mais_caro
      
    
    def produto_mais_barato(self):
      
        menor = self.produtos[0]
        for produto in self.produtos:
            if produto.preco < menor.preco:
                menor = produto
        return menor
 

    def valor_total_estoque(self):
        total = 0
        for produto in self.produtos:
            total += produto.preco * produto.quantidade
        return total
        
    #endregion
    
    #region extra
    def entrada_estoque(self, id, quantidade):
        produto = self.buscar_produto_por_id(id)
        if produto:
                produto.quantidade += quantidade 
        else: raise ValueError("Produto Inexistente") 

    def saida_estoque(self, id, quantidade):
        produto = self.buscar_produto_por_id(id)
        if quantidade > produto.quantidade:
            raise ValueError("estoque insuficiente")

        produto.quantidade -= quantidade
            
    #endregion
