from abc import ABC, abstractmethod

class Delivery(ABC):
    def __init__(self, client_name, distance_km):
        self.client_name = client_name
        self.distance_km = distance_km

    @abstractmethod
    def calculate_cost(self):
        pass

    def show_detail(self):
        return f"Cliente: {self.client_name}, Distancia: {self.distance_km} km"

class StandardDelivery(Delivery):
    def calculate_cost(self):
        return 5 + self.distance_km * 1  

class ExpressDelivery(Delivery):
    def calculate_cost(self):
        return 10 + self.distance_km * 2  
