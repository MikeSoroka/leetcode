class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.purchaces = 0
        self.n = n
        self.discount = discount
        self.prices = {products[i]: prices[i] for i in range(len(products))}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0
        for prod, am in zip(product, amount):
            bill += am * self.prices[prod]

        self.purchaces += 1
        if self.purchaces == self.n:
            self.purchaces = 0
            return bill * ((100.0 - self.discount) / 100)

        return bill

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)