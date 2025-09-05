import random
from hashlib import md5
from datetime import datetime

now = datetime.now()
print(datetime.now().strftime('%Y-%m-%D-%A дней назад %d'))
print(datetime.now().date())
print(((datetime.now() - now).days))