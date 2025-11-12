class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.currency = "ARS" 
        return cls._instance

    def show_config(self):
        return f"Moneda actual: {self.currency}"
