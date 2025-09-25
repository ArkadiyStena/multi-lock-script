from pytoniq import *
from pytoniq_core.crypto.keys import mnemonic_to_private_key
import os

JETTON_MINTER_ADDRESS = "JETTON_MINTER_ADDRESS"
WALLET_ADDRESS = "YOUR_WALLET_ADDRESS"
MNEMONIC = os.getenv("MNEMONIC").split(" ")
PRIVATE_KEY = mnemonic_to_private_key(MNEMONIC)[1]

TOKEN_NAME = "EVAA"
TOKEN_DECIMALS = 9
COMMENT = "Private sale"  # максимум 16 символов
IMAGE_URL = "https://jvault.xyz/static/images/locker-image.png"  # тут может быть любая картинка

FACTORY_ADDRESS = "EQCSFRiFm_qjv7W6S9xjI7ZY2XJecUhd4VymLglsOE88lMYH"
ONE_DAY = 24 * 60 * 60