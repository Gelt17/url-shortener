import random
import string

def generate_short_id(lenght: int = 6) -> str:
     """Генерирует случайный короткий идентификатор из букв и цифр."""

     chars = string.ascii_letters + string.digits
     return ''.join(random.choices(chars, k=lenght))