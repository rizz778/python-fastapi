
class InventoryItem:

    def __init__(self,name,price,stock=0):
        #function for removing leading white space
        name.lstrip()
        if(not name):
            raise ValueError("Name cannot be empty")
        self._name=name
        self._price=price
        self._stock=stock
    
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self,price):
        if price<=0:
            raise ValueError("Price cannot be negative")
        self._price=price
    
    @property
    def stock(self):
        return self._stock
    
    @price.setter
    def price(self,stock):
        if stock<=0:
            raise ValueError("Stock cannot be negative")
        self._stock=stock

    @property
    def total_value(self):

        return self._stock*self._price
        
