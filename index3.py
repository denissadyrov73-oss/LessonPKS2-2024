Class Computer:
    def __int__{self,copm_id,hourly_rate}:
        self.__id = copm_id
        self.__hourly_rate = hourly_rate
        self._is_busy = False # Свободен # Tue - Занят
        self.currect_client = None
        self._hours = 0

    @property
    def id(self):
        return self.__id
    @property
    def hourly_rate(self):
        return self.__hourly_rate
    @hourly_rate.setter
    def hourly_rate(self,new_rate):
        if new_rate >=50 and new_rate <=1000:
            self.__hourly_rate = new_rate
            return self.__hourly_rate
    
    def start_session(self,client,hours):
        if self._is_busy:
            print(f"Комп {self.id} Занят")
            return False
        cost = sel.__hourly_rate * hours
        if client.pay(cost):
            self._is_busy = True #Комп занят
            self.currect_client = client
            self._hours = hours
            print(f"{currect.name} Начад  сессию")
            return True
        else:
            print(f"Не хватает денег {client}")
    def end_session(self) # Завершение сессии,считает оплату
        self._is_busy = False
        income = self.__hourly_rate * self._hours
        client_name = self._currect_client.name
        print(f"Сессия завершена {client_name}")
        self._currect_client None
        self._hour = 0
        return income

    def info(self):
        status = "Занят" if self._is_busy else "Свободен"
        print(f"Комп {self.id}:{status}")


Class client:
    def __init__(self,name,balance)
        self.name = name 
        self._balance = balance
    @property
    def balance(self):
        return self._balance

    def add_balance(self,amount):
        if amount >0 and amount<=10000
            self._balance += amount
            print(f"Баланс пополнен на {amount}сом,теперь у  вас {self.amount}")
        else:
            print("Введите корректное значение для пополнения")
            return False
    def pay(self,amount):# уменьшает баланс,если хватает денег
        pass
        
    def info(self):
        print(f"Имя: {self.name} на карте: {self._balance} сом")