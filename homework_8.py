# Створіть програму, яка використовує модуль logging для запису повідомлення рівня "INFO" із
# поточною датою у форматі "Рік-Місяць-День".

import logging
from datetime import datetime
logging.info("Program started")
logging.basicConfig(level= logging.INFO,
                    filename= "logs.log",
                    format="%(asctime)s - %(levelname)s - %(message)s", datefmt="%Y-%m-%d")
