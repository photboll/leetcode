# @lc app=leetcode id=1357 slug=apply-discount-every-n-orders lang=python3
#
# [1357] Apply Discount Every n Orders
# Difficulty: Medium
# Tags: Array, Hash Table, Design
# URL: https://leetcode.com/problems/apply-discount-every-n-orders/
#
# @lc code=start
class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.counter = 0
        self.discount = discount
        self.product2price = {}
        for product_id, price in zip(products, prices):
            self.product2price[product_id] = price
            
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        factor = 1
        if self.counter % self.n == self.n -1:
            factor = (100 - self.discount) / 100
        self.counter = (self.counter + 1) % self.n
        
        total = 0
        for id, amt in zip(product, amount):
            total += self.product2price[id] * factor * amt
        return total 


        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)

# @lc code=end
