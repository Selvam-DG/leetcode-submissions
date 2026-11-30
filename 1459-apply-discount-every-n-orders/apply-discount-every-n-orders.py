class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.prices = dict(zip(products,prices))
        self.customer_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        bill_amount = 0
        for prod, amnt in zip(product, amount):
            bill_amount += amnt * self.prices[prod]
        if self.customer_count % self.n == 0:
            bill_amount = bill_amount * (100 - self.discount) / 100
        
        return float(bill_amount)

        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)