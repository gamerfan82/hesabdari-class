from jdatetime import date, datetime
class Item_Shop:
    def __init__(self, name:str, price:int, count:float, type_count:str="عدد"):
        self.name = name
        self.price = price
        self.count = count
        self.type_count = type_count
    def state(self):
        if self.count > 0:
            return True
        else:
            return False
    def update(self, count:float, price:int=0):        
        self.count += count
        if price != 0 :
            self.price = price

class Payment:
    def __init__(self, cash:int, credit:int, date_credit:date=0):
        self.cash = cash
        self.credit = credit
        self.date_credit = date_credit
    def get_date_credit(self):
        if self.credit > 0:
            return (datetime.today().date() - self.date_credit).days





p1 = Payment(1000, 10, date(1401, 1, 22))
print(p1.date_credit.strftime("%Y/%m/%d"))
print(p1.get_date_credit())
