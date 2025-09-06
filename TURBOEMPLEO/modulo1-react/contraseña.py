
import string
import random


longitud=8
caracteres= string.ascii_letters+ string.digits+string.punctuation
contraseña= ''.join(random.choice(caracteres) for _ in range(longitud))
print(f"contraseña generada es:{contraseña}")
