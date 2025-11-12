class PricingStrategy:
    def calculate_price(self, base_cost):
        pass

class NormalStrategy(PricingStrategy):
    def calculate_price(self, base_cost):
        return base_cost

class DiscountStrategy(PricingStrategy):
    def calculate_price(self, base_cost):
        return base_cost * 0.9

class PremiumStrategy(PricingStrategy):
    def calculate_price(self, base_cost):
        return base_cost * 1.2
