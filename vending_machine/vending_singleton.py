from collections import defaultdict

class VendingMachine:
    _instance = None
    _initialised = False

    def __init__(self):
        if self._initialised:
            return
        
        self._initialised = True
        self.product_db_qt = defaultdict(int)
        self.product_db_name = {}
        self.money_db = defaultdict(int)
        self.state = 0


    def __new__(cls,*args,**kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def insert_coins(self):
        print('---INSERTING COINS---')
        print("ENTER 0 to exit else denomination followed by quantity")
        while True:
            s = input('__enter choice: ')
            if s == '0':
                break
            else:
                den,n = list(map(int,input().split()))
                self.money_db[den] += n

    def select_item(self):
        print('----SELECTING ITEM-----')
        for i in self.product_db_qt:
            print('*'*10)
            print('Product id : ',i)
            print(f"Product_name : {self.product_db_name[i]}")
            print(f"Product_quantity : {self.product_db_qt[i]}")
            
        print("Enter 0 to exit else product_id followed by quantity")
        while True:
            s = input("__enter choice: ")
            if s == '0':
                break
            

            
        
    
