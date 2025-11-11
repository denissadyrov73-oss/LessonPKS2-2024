Class Transport:
    def __init__(self,speed,capacity):
        self._speed = speed
        self._capacity = capacity

    def start(self): #сообщение,что транспорт начал движение
        print("Транспорт начал движение")
    def stop(self): #сообщение,что транспорт остановился
        print("Транспорт остановил движение")
    def info(self): #строку с основной инфо о транспорте
        print(f"скорость {self._speed} км/,вместимость {self._capacity}чел")

Class Car(Transport):
    def __init__(self,speed,capacity,brand):
        super().__init__(speed,capacity)
        self.brand = brand # марка автомобиля


    def info(self):
        base_info = super().info()
        print(f"Автомобиль {self.brand}: {base_info}")

Class Bus(Transport)
    def __init__(self,speed,capacity,route_number):
        super().__init__(speed,capacity)
        self.route_number = route_number # номер маршрута


    def info()
    base_info = super().info()
    print(f"Автобус {self.route_number}:{base_info}")



    Class Electric:
    def __init__(self,battery_level):
        self,battery_level = battery_level

    def charge(self):
        self battery_level = 100
        print("Батарейка заряжена")

    def battery_status(self):
        print(f"Заряд батареи:v{self._battery_level}")

Class ElectricCar(Car,Electric):
    def __init__(self,speed,capacity,brand,battery_level):
        Car.__init__(speed,capacity,brand)
        Electric.__init__(self,battery_level)

    def info(self):
        car_info = super().info()
        print(f"Электромобиль {self.brand}:{car_info}, заряд {self._battery_level}%")

tesla = ElectricCar(120,5, 'Tesla',85)
tesla.start()
tesla.charge()
tesla.info()

bus = Bus(50,40,13)
bus.start()
bus.info()



