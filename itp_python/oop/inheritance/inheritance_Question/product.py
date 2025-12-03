class product:
    def __init__(self,p_id,p_name,location,manufacture):
        self.p_id = p_id
        self.p_name = p_name
        self.location = location
        self.manufacture = manufacture
        
    def p_data(self):
        return (f" p_id : {self.p_id}\n p_name : {self.p_name}\nlocation: {self.location}\n manufacture : {self.manufacture }")
    
product1 = product(10,"laptop","pune","google")
print(product1.p_data())