from src.domain.delivery import StandardDelivery, ExpressDelivery
from src.service.strategy import NormalStrategy, DiscountStrategy, PremiumStrategy
from src.service.config import Config

def main():
    config = Config()
    print("=== CONFIGURACIÓN GLOBAL ===")
    print(config.show_config())
    print()

    normal_strategy = NormalStrategy()
    discount_strategy = DiscountStrategy()
    premium_strategy = PremiumStrategy()

    deliveries = [
        StandardDelivery("Juan Pérez", 5),
        ExpressDelivery("Ana Gómez", 10),
    ]

    print("=== CALCULO DE COSTOS (polimorfismo) ===")
    for d in deliveries:
        base = d.calculate_cost()
        print(f"{d.show_detail()} | Costo base: {base:.2f} {config.currency}")
    print()

    delivery = StandardDelivery("Carlos Ruiz", 8)
    print("=== CAMBIO DINÁMICO DE ESTRATEGIA ===")
    print(f"Entrega inicial: {delivery.show_detail()} | Base: {delivery.calculate_cost():.2f} {config.currency}")

    total_normal = normal_strategy.calculate_price(delivery.calculate_cost())
    print(f"- NormalStrategy -> {total_normal:.2f} {config.currency}")

    total_discount = discount_strategy.calculate_price(delivery.calculate_cost())
    print(f"- DiscountStrategy -> {total_discount:.2f} {config.currency}")

    total_premium = premium_strategy.calculate_price(delivery.calculate_cost())
    print(f"- PremiumStrategy -> {total_premium:.2f} {config.currency}")

    print("\n=== RESULTADOS DE PEDIDOS ===")
 
    t1 = normal_strategy.calculate_price(deliveries[0].calculate_cost())
    t2 = discount_strategy.calculate_price(deliveries[1].calculate_cost())
    print(f"{deliveries[0].show_detail()} | Costo final: {t1:.2f} {config.currency}")
    print(f"{deliveries[1].show_detail()} | Costo final: {t2:.2f} {config.currency}")


if __name__ == "__main__":
    main()