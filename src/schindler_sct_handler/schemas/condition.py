import logging
from ..dictionaries.service_variables import *

logger = logging.getLogger('sct_validator')


class Condition:
    def __init__(self, data):
        try:
            self.var_nbr = (data.pop(0) << 8) | data.pop(0)     # Байты 0 и 1 - идентификатор переменной
            self.operator = (data.pop(0) << 8) | data.pop(0)    # Байты 2 и 3 - идентификатор оператора (и/или)
            self.const_type = (data.pop(0) << 8) | data.pop(0)  # Байты 4 и 5 - тип переменной (cc/cv)
            self.join = (data.pop(0) << 8) | data.pop(0)        # Байты 6 и 7 - флаг окончания условия

            if len(data) > 0:
                logger.warning(f"Excessive bytes in condition {self.var_nbr}:"
                               f"{' '.join('0x{:02x}'.format(b) for b in data)}")

        except:
            logger.error(f"Error parsing condition")

    def full_info(self):
        """ Info about Condition in 1 line:
        - Variable, operator, value, join-type-to-next-condition
        """
        vrb = VAR_BY_ID[self.var_nbr][0]
        opr = OPERATOR[self.operator]
        if self.operator < 255:
            tpe = VAR_TYPES.get(VAR_BY_ID[self.var_nbr][1], VAR_BY_ID[self.var_nbr][1])
            if type(tpe) is dict:
                vle = tpe[self.const_type]
            else:
                vle = self.const_type
        else:
            vle = VAR_BY_ID[self.const_type][0]
        return f"{vrb} {opr} {vle}" + JOINS[self.join]

    def to_bytes(self):
        """ Creates bytearray (bin data of condition) """
        result = bytearray()
        result.extend(int.to_bytes(self.var_nbr, length=2, byteorder='big'))
        result.extend(int.to_bytes(self.operator, length=2, byteorder='big'))
        result.extend(int.to_bytes(self.const_type, length=2, byteorder='big'))
        result.extend(int.to_bytes(self.join, length=2, byteorder='big'))
        return result

    def to_string(self):
        """ Info about Condition in 1 string:
        - Variable, operator, value, join-type-to-next-condition
        """
        vrb = VAR_BY_ID[self.var_nbr][0]
        opr = OPERATOR[self.operator]
        if self.operator < 255:
            tpe = VAR_TYPES.get(VAR_BY_ID[self.var_nbr][1], VAR_BY_ID[self.var_nbr][1])
            if type(tpe) is dict:
                vle = tpe[self.const_type]
            else:
                vle = self.const_type
        else:
            vle = VAR_BY_ID[self.const_type][0]
        return [f"{vrb} {opr} {vle}", JOINS_STRINGS[self.join]]
