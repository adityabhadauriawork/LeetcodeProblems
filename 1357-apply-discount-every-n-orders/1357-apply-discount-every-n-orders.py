class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        # Map each product ID to its price for O(1) lookup
        self.product_prices = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        
        # Calculate the base total
        total_bill = sum(
            self.product_prices[p] * qty for p, qty in zip(product, amount)
        )
        
        # Apply discount on every nth customer
        if self.customer_count % self.n == 0:
            total_bill *= (100 - self.discount) / 100
            
        return total_bill
