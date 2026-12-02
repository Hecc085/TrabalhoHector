from abc import ABC, abstractmethod


# ==========================================
# PRODUTO
# ==========================================

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


# ==========================================
# ITEM DO CARRINHO
# ==========================================

class ItemCarrinho:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    def calcular_subtotal(self):
        return self.produto.preco * self.quantidade


# ==========================================
# CUPOM DE DESCONTO
# ==========================================

class CupomDesconto:
    def __init__(self, codigo, percentual):
        self.codigo = codigo
        self.percentual = percentual

    def aplicar_desconto(self, valor):
        return valor * (self.percentual / 100)


# ==========================================
# STRATEGY - FRETE
# ==========================================

class FreteStrategy(ABC):

    @abstractmethod
    def calcular_frete(self, subtotal):
        pass


class FreteNormal(FreteStrategy):

    def calcular_frete(self, subtotal):
        return 20.00


class FreteExpresso(FreteStrategy):

    def calcular_frete(self, subtotal):
        return 35.00


class FreteGratis(FreteStrategy):

    def calcular_frete(self, subtotal):
        return 0.00


# ==========================================
# FACTORY METHOD
# ==========================================

class FreteFactory(ABC):

    @abstractmethod
    def criar_frete(self):
        pass


class FreteNormalFactory(FreteFactory):

    def criar_frete(self):
        return FreteNormal()


class FreteExpressoFactory(FreteFactory):

    def criar_frete(self):
        return FreteExpresso()


class FreteGratisFactory(FreteFactory):

    def criar_frete(self):
        return FreteGratis()


# ==========================================
# CARRINHO
# ==========================================

class Carrinho:

    def __init__(self):
        self.itens = []
        self.cupom = None
        self.frete = FreteNormal()

    def adicionar_item(self, produto, quantidade):
        item = ItemCarrinho(produto, quantidade)
        self.itens.append(item)

    def calcular_subtotal(self):
        total = 0

        for item in self.itens:
            total += item.calcular_subtotal()

        return total

    def aplicar_cupom(self, cupom):
        self.cupom = cupom

    def calcular_desconto(self):
        if self.cupom is not None:
            return self.cupom.aplicar_desconto(
                self.calcular_subtotal()
            )

        return 0.00

    def calcular_frete(self):
        return self.frete.calcular_frete(
            self.calcular_subtotal()
        )

    def calcular_total(self):
        subtotal = self.calcular_subtotal()
        desconto = self.calcular_desconto()
        frete = self.calcular_frete()

        return subtotal - desconto + frete

    def definir_frete(self, frete):
        self.frete = frete

    def mostrar_carrinho(self):

        print("\n========== CARRINHO ==========")

        if len(self.itens) == 0:
            print("Carrinho vazio.")
            return

        for item in self.itens:
            subtotal_item = item.calcular_subtotal()

            print(
                f"Produto: {item.produto.nome}"
            )
            print(
                f"Quantidade: {item.quantidade}"
            )
            print(
                f"Preco: R$ {item.produto.preco:.2f}"
            )
            print(
                f"Subtotal: R$ {subtotal_item:.2f}"
            )
            print("------------------------------")

        print(
            f"Subtotal: R$ {self.calcular_subtotal():.2f}"
        )

        print(
            f"Desconto: R$ {self.calcular_desconto():.2f}"
        )

        print(
            f"Frete: R$ {self.calcular_frete():.2f}"
        )

        print(
            f"TOTAL: R$ {self.calcular_total():.2f}"
        )

        print("==============================\n")


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

def main():

    carrinho = Carrinho()

    while True:

        print("\n========== MENU ==========")
        print("1 - Adicionar produto")
        print("2 - Visualizar carrinho")
        print("3 - Escolher frete")
        print("4 - Aplicar cupom")
        print("5 - Finalizar compra")
        print("0 - Sair")
        print("==========================")

        opcao = input("Escolha uma opcao: ")

        # ----------------------------------
        # ADICIONAR PRODUTO
        # ----------------------------------

        if opcao == "1":

            nome = input("Nome do produto: ")

            try:
                preco = float(
                    input("Preco do produto: R$ ")
                )

                quantidade = int(
                    input("Quantidade: ")
                )

                if preco <= 0:
                    print("O preco deve ser maior que zero.")
                    continue

                if quantidade <= 0:
                    print("A quantidade deve ser maior que zero.")
                    continue

                produto = Produto(nome, preco)

                carrinho.adicionar_item(
                    produto,
                    quantidade
                )

                print("Produto adicionado com sucesso!")

            except ValueError:

                print(
                    "Erro: digite um preco e uma quantidade validos."
                )

        # ----------------------------------
        # VISUALIZAR CARRINHO
        # ----------------------------------

        elif opcao == "2":

            carrinho.mostrar_carrinho()

        # ----------------------------------
        # ESCOLHER FRETE
        # ----------------------------------

        elif opcao == "3":

            print("\n========== FRETE ==========")
            print("1 - Frete Normal - R$ 20.00")
            print("2 - Frete Expresso - R$ 35.00")
            print("3 - Frete Gratis - R$ 0.00")
            print("============================")

            tipo = input("Escolha o frete: ")

            if tipo == "1":

                factory = FreteNormalFactory()
                frete = factory.criar_frete()

                carrinho.definir_frete(frete)

                print("Frete normal selecionado.")

            elif tipo == "2":

                factory = FreteExpressoFactory()
                frete = factory.criar_frete()

                carrinho.definir_frete(frete)

                print("Frete expresso selecionado.")

            elif tipo == "3":

                factory = FreteGratisFactory()
                frete = factory.criar_frete()

                carrinho.definir_frete(frete)

                print("Frete gratis selecionado.")

            else:

                print("Opcao de frete invalida.")

        # ----------------------------------
        # APLICAR CUPOM
        # ----------------------------------

        elif opcao == "4":

            codigo = input(
                "Digite o codigo do cupom: "
            ).upper()

            if codigo == "DESCONTO10":

                cupom = CupomDesconto(
                    "DESCONTO10",
                    10
                )

                carrinho.aplicar_cupom(cupom)

                print(
                    "Cupom de 10% aplicado com sucesso!"
                )

            elif codigo == "DESCONTO20":

                cupom = CupomDesconto(
                    "DESCONTO20",
                    20
                )

                carrinho.aplicar_cupom(cupom)

                print(
                    "Cupom de 20% aplicado com sucesso!"
                )

            else:

                print("Cupom invalido.")

        # ----------------------------------
        # FINALIZAR COMPRA
        # ----------------------------------

        elif opcao == "5":

            if len(carrinho.itens) == 0:

                print(
                    "\nNao e possivel finalizar uma compra"
                    " com o carrinho vazio."
                )

            else:

                print(
                    "\n========== RESUMO DA COMPRA =========="
                )

                for item in carrinho.itens:

                    print(
                        f"{item.produto.nome} - "
                        f"Quantidade: {item.quantidade} - "
                        f"Subtotal: R$ "
                        f"{item.calcular_subtotal():.2f}"
                    )

                subtotal = carrinho.calcular_subtotal()
                desconto = carrinho.calcular_desconto()
                frete = carrinho.calcular_frete()
                total = carrinho.calcular_total()

                print("--------------------------------------")
                print(f"Subtotal: R$ {subtotal:.2f}")
                print(f"Desconto: R$ {desconto:.2f}")
                print(f"Frete: R$ {frete:.2f}")
                print(f"TOTAL: R$ {total:.2f}")
                print("======================================")

                print("\nCompra finalizada com sucesso!")

        # ----------------------------------
        # SAIR
        # ----------------------------------

        elif opcao == "0":

            print("Programa encerrado.")
            break

        else:

            print("Opcao invalida. Tente novamente.")


# ==========================================
# INICIO DO PROGRAMA
# ==========================================

if __name__ == "__main__":
    main()