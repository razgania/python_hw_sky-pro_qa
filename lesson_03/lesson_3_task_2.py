from smartphone import Smartphone

catalog = [
    Smartphone("Apple iPhone", "17 Pro Max", "+79874561213"),
    Smartphone("Samsung Galaxy", "S26 Ultra", "+79276548974"),
    Smartphone("Google", "Pixel 10", "+79995826354"),
    Smartphone("Honor", "Magic 8 Pro", "+79756982541"),
    Smartphone("Realme", "GT 8 Pro", "+79903217485")
]
for smartphone in catalog:
    print(f"{smartphone.brand} - {smartphone.model} . {smartphone.number}")
