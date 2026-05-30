class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, rating):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.rating = rating

    def describe_restaurant(self):
        print(f"Название: {self.restaurant_name}, Тип: {self.cuisine_type}, Рейтинг: {self.rating}")

    def open_restaurant(self):
        print("Ресторан открыт")

    def edit_rating(self,new_rating):
        self.rating = new_rating

class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, rating, flavors,local,time):
        super().__init__(restaurant_name,cuisine_type,rating)
        self.flavors = flavors
        self.local = local
        self.time = time
        self.stick = []
        self.soft = []
        self.cup = []

    def describe_restaurant(self):
        print(f"Название: {self.restaurant_name}, "
              f" Тип: {self.cuisine_type}, "
              f" Рейтинг: {self.rating}, "
              f"Список ароматизаторов: {", ".join(self.flavors)}, "
              f"Локация: {self.local}, "
              f"Время: {self.time}")

    def show_flavors(self):
        print(f"Список ароматизаторов: {", ".join(self.flavors)}")

    def add_flavors(self,flavor):
        self.flavors.append(flavor)

    def delete_flavors(self,flavor):
        self.flavors.remove(flavor)

    def search_flavors(self,flavor):
        return flavor in self.flavors

    def add_stick(self, flavor):
        self.stick.append(flavor)

    def show_stick(self):
        print("Палочка:", ", ".join(self.stick))

    def add_soft(self, flavor):
        self.soft.append(flavor)

    def show_soft(self):
        print("Мягкое:", ", ".join(self.soft))

    def add_cup(self, flavor):
        self.cup.append(flavor)

    def show_cup(self):
        print("Стаканчик:", ", ".join(self.cup))



newRestaurant = IceCreamStand("Морской конек",
                              "Средиземноморская кухня",
                              3,
                              ["Шоколад", "Ваниль"],
                              "СПБ",
                              "12:00-18:00")

newRestaurant.describe_restaurant()
newRestaurant.show_flavors()
newRestaurant.add_flavors("Клубника")
newRestaurant.delete_flavors("Ваниль")
newRestaurant.show_flavors()

if newRestaurant.search_flavors("Клубника"):
    print("Да")
else:
    print("Нет")

newRestaurant.add_stick("Ваниль на палочке")
newRestaurant.add_soft("Мягкая Ваниль")
newRestaurant.add_cup("Ваниль в стаканчике")
newRestaurant.show_stick()
newRestaurant.show_soft()
newRestaurant.show_cup()
