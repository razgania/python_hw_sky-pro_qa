class Address:
    def __init__(self, postal_code, city, street, home, apartment):
        self.postal_code = postal_code
        self.city = city
        self.street = street
        self.home = home
        self.apartment = apartment

    def __str__(self):
        return f"{self.postal_code}, {self.city},\
        {self.street}, {self.home}, {self.apartment}"
