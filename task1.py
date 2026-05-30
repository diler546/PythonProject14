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
    def __init__(self, restaurant_name, cuisine_type, rating, flavors):
        super().__init__(restaurant_name,cuisine_type,rating)
        self.flavors = flavors

    def show_flavors(self):
        print(f"Список ароматизаторов: {", ".join(self.flavors)}")


newRestaurant = IceCreamStand("Морской конек", "Средиземноморская кухня", 3, ["Шоколад", "Ваниль"])

newRestaurant.show_flavors()


