#Variant 9: Stationery Supply Manager
def track_change(func):
    def wrapper(*args, **kwargs):
        return_value = func(*args, **kwargs)
        print(f"[STOCK] {return_value}")
        return return_value
    return wrapper

class Supply:
    _all_supplies = []
    def __init__(self, name, unit_price:float, stock:int):
        self.name = name 
        self.unit_price = unit_price
        self.stock = stock
        Supply._all_supplies.append(self)

    @track_change
    def add_stock(self, amount):
        self.stock += amount
        return f"{self.name}: added {amount}, now {self.stock}"
    
    @track_change
    def distribute(self, amount):
        if amount > self.stock:
            return f"Not enough {self.name} in storage"    
        self.stock -= amount
        return f"{self.name}: distributed {amount}, now {self.stock}"
        
    def total_cost(self):
        return round(self.unit_price * self.stock, 2)
    
    @classmethod
    def from_purchase_order(cls, entry):
        name, price, stock = entry.split(":")
        name, price, stock = name, float(price), int(stock)
        return cls(name, price, stock)
    
    @staticmethod
    def is_valid_code(code):
        is_valid = False
        if code[:4] == "SUP-":
            is_valid = True
            for char in code[4:]:
                if not char in "1234567890":
                    is_valid = False
            is_valid = True
        return is_valid
        
        
        return code[4] == "SUP-" and (char in "0123456789" for char in code[4:])
        
    @classmethod 
    def office_value(cls):
        total = 0
        for supplier in cls._all_supplies:
            total += supplier.total_cost()
        return round(total, 2)
    
s1 = Supply("Notebooks", 4.50, 40)
s2 = Supply.from_purchase_order("Markers:2.80:25")

s1.add_stock(10)
s1.distribute(35)
s1.distribute(100)
s2.distribute(5)

print(f"{s1.name}: cost = ${s1.total_cost()}")
print(f"{s2.name}: cost = ${s2.total_cost()}")

print(f"Valid code 'SUP-007': {Supply.is_valid_code('SUP-007')}")
print(f"Valid code 'OFF-010': {Supply.is_valid_code('OFF-010')}")
print(f"Office total: ${Supply.office_value()}")




