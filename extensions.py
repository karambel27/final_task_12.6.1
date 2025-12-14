import requests
import json
from config import keys


class APIException(Exception):
    pass


class Convector:
    @staticmethod
    def get_price(base, quete, amount):
        if base not in keys:
            raise APIException(f'Не найдена валюта: {base}')
        if quete not in keys:
            raise APIException(f'Не найдена валюта: {quete}')
        if base == quete:
            raise APIException('Валюты не могут быть одинаковы')
        if not amount.isdigit():
            raise APIException(f'Неверный тип данных: {amount}')
        if float(amount) <= 0:
            raise APIException('Число переводимой валюты не может быть 0 или меньше')

        r = requests.get(f'https://min-api.cryptocompare.com/data/price?fsym={keys[base][0]}&tsyms={keys[quete][0]}')
        return round(r.json()[keys[quete][0]] * float(amount), 2)
