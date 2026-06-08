class Produto:
    
    contador_id = 1
    def __init__(self, nome, preco, quantidade):

        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
        self.id = Produto.contador_id
        Produto.contador_id += 1


    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, n):

        if not n or len(n) < 3:
            raise ValueError("Nome deve ter no minímo 3 caracteres. ")  
        
        self._nome = n
    
    @property
    def preco(self):
        return self._preco

    @preco.setter
    def preco(self, p):
        if p < 0:
            raise ValueError("preço não pode ser negativo. ")
        
        self._preco = p

    @property
    def quantidade(self):
        return self._quantidade

    @quantidade.setter
    def quantidade(self, q):
        if q < 0:
            raise ValueError("quantidade não pode ser negativa. ")
        
        self._quantidade = q

    def exibir_dados(self):
        print(f"Produto:\t{self.nome} \nPreço:\t{self.preco} \nQuantidade:\t{self.quantidade} ")

    
    
