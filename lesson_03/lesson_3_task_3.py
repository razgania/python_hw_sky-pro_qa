from adress import Address
from mailing import Mailing

address1 = Address(431048, "Дракино", "Садовая", 112, 1)
address2 = Address(431030, "Торбеево", "Больничная", 28, 2)

mailing = Mailing(
    to_address=address1,
    from_address=address2,
    cost=500,
    track="TRACK123"
    )
print(f"Отправление {mailing.track} из {mailing.from_address} в \
      {mailing.to_address}. Стоимость {mailing.cost} рублей.")
