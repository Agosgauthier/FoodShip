# 🛵 FoodShip Delivery

Proyecto que integra **Herencia y Polimorfismo**, **Singleton** y **Strategy**, aplicados a un sistema de envíos simple.

---

## 🔹 Herencia y Polimorfismo
- `Delivery` (en `src/domain/delivery.py`) es una clase abstracta.
- `StandardDelivery` y `ExpressDelivery` heredan y redefinen `calculate_cost()`.
- `show_detail()` es polimórfico: se llama igual en todos los tipos, pero devuelve resultados diferentes.

---

## 🔹 Patrón Singleton
- `Config` (en `src/service/config.py`) garantiza que solo exista una instancia de configuración global.
- Maneja la moneda utilizada en todo el sistema.
- Usada en `main.py` desde cualquier parte del código.

---

## 🔹 Patrón Strategy
- `PricingStrategy` define una interfaz común (`calculate_price()`).
- Estrategias concretas:
  - `NormalStrategy`
  - `DiscountStrategy`
  - `PremiumStrategy`
- Se puede **cambiar dinámicamente** la estrategia de precios en tiempo de ejecución, sin usar condicionales.

---

## 🔹 Integración
- `main.py` crea entregas, aplica estrategias y usa la configuración global.
- Demuestra:
  - Polimorfismo en acción (subclases diferentes, mismo método).
  - Cambio dinámico de estrategia.
  - Singleton global accesible.

---

## ▶️ Ejecución
Ejecutar desde la raíz del proyecto:

```bash
python -m src.main
