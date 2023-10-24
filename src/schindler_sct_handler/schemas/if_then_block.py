import logging
from .condition import Condition
from .function import Function

logger = logging.getLogger('sct_validator')


class IfThenBlock:
    def __init__(self, data, f_type):
        self.if_block = []
        self.then_block = []
        self.used_cbms = []

        try:
            # Read conditional blocks
            quantity_of_conditions = (data.pop(0) << 8) | data.pop(0)
            for j in range(quantity_of_conditions):
                self.if_block.append(Condition(data[0:8]))
                del data[0:8]

            # Read functions blocks
            quantity_of_functions = (data.pop(0) << 8) | data.pop(0)
            for j in range(quantity_of_functions):
                function_length = data[1]
                function = Function(data[0:function_length], f_type)
                self.then_block.append(function)
                if function.f_id == 7:
                    self.used_cbms.append(function.f_params['cabin_soll_id'])
                del data[0:function_length]

            if len(data) > 0:
                logger.warning(f"Excessive bytes in if-then-block:"
                               f"{' '.join('0x{:02x}'.format(b) for b in data)}")

        except:
            logger.error(f"Error parsing service")

    def full_info(self):
        """ Detailed info about If-Then_block:
        - IF block (list of conditions)
        - THEN block (list of Functions)
        """
        if self.if_block:
            print(f"\t\t\tIF")
            print("\t\t\t\t(", end="")
            out = ""
            for condition in self.if_block:
                out = out + condition.full_info()
                if condition.join == 0 or condition.join == 2:
                    print(out)
                    out = "\t\t\t\t("

        if self.then_block:
            print(f"\t\t\tTHEN")
            for function in self.then_block:
                print("\t\t\t\t", end="")
                function.full_info()

    def to_bytes(self):
        """ Creates bytearray (bin data of if-then-block) """
        result = bytearray()
        result.extend(int.to_bytes(len(self.if_block), length=2, byteorder='big'))
        for condition in self.if_block:
            result.extend(condition.to_bytes())
        result.extend(int.to_bytes(len(self.then_block), length=2, byteorder='big'))
        for function in self.then_block:
            result.extend(function.to_bytes())
        return result

    def to_text(self):
        """ If-Then_block in text:
        - IF block (list of strings)
        - THEN block (list of strings)
        """
        conditions = [condition.to_string() for condition in self.if_block] if self.if_block else []
        conditions_strings = [item for condition in conditions for item in condition]
        functions_strings = [function.to_string() for function in self.then_block] if self.then_block else []
        return {'if': conditions_strings, 'then': functions_strings}
