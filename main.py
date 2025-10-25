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
    def __init__(self, total_price:int, cash:int, date_credit:date=0):
        self.pay = []
        self.pay.append([cash, datetime.now().replace(second=0, microsecond=0)])
        self.total_price = total_price
        self.date_credit = date_credit

    def append_pay(self, cash:int):
        self.pay.append([cash, datetime.now().replace(second=0, microsecond=0)])

    def get_total_pay(self):
        pays = 0
        for i in self.pay:
            pays += i[0]
        return pays    

    def get_date_credit(self):
        if self.total_price - self.get_total_pay() > 0:
            return (datetime.today().date() - self.date_credit).days





p1 = Payment(1000, 400, date(1401, 1, 22))
print(p1.date_credit.strftime("%Y/%m/%d"))
print(p1.get_date_credit())
p1.append_pay(500)
print(p1.get_total_pay())
print(p1.get_date_credit())
print(p1.pay)
