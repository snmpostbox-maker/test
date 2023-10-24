import logging
from ..dictionaries.service_functions import S_FUNC_BY_ID
from ..dictionaries.basic_functions import B_FUNC_BY_ID

FUNC_TYPES = {
    'service': S_FUNC_BY_ID,
    'basic': B_FUNC_BY_ID
}

logger = logging.getLogger('sct_validator')


def get_params(fid, byte_array, f_type):
    FUNC_BY_ID = FUNC_TYPES[f_type]
    result = {}
    for parameter_description in FUNC_BY_ID[fid][1]:
        parameter_name = parameter_description[0]
        parameter_size = parameter_description[2]
        if len(byte_array) >= parameter_size:
            parameter_value = byte_array.pop(0)
            for i in range(parameter_size - 1):
                parameter_value = (parameter_value << 8) | byte_array.pop(0)
        else:
            func_by_id = FUNC_TYPES[f_type]
            logger.warning(f"Function {fid} ({func_by_id[fid][0]}). "
                           f"Not enough bytes for parameters")
            parameter_value = '?'
        result[parameter_name] = parameter_value

    if len(byte_array) > 0:
        add_bytes = byte_array
        func_by_id = FUNC_TYPES[f_type]
        logger.warning(f"Function {fid} ({func_by_id[fid][0]}). "
                       f"Additional bytes found:"
                       f"{' '.join('0x{:02x}'.format(b) for b in byte_array)}")
    else:
        add_bytes = None
    return result, add_bytes


def read_functions(data_block, quantity, f_type):
    functions = []
    for j in range(quantity):
        function_length = data_block[1]
        function = Function(data_block[0:function_length], f_type)
        del data_block[0:function_length]
        functions.append(function)
    return functions


class Function:
    def __init__(self, data, f_type):
        try:
            self.f_type = f_type                                    # "service" или "basic"
            self.f_id = data.pop(0)                                 # 1ый байт - идентифкатор функции
            self.f_length = data.pop(0)                             # 2ой байт - длина функции в байтах
            self.f_param_mask = (data.pop(0) << 8) | data.pop(0)    # 3 и 4ый байты - маска (cc/cv)
            self.f_param_length = data.pop(0)                       # 5ый байт - размер массива параметров в байтах
            self.f_params_raw = data[0:self.f_param_length]
            self.f_params, self.f_add_bytes = get_params(self.f_id, data[0:self.f_param_length], f_type)
            del data[0:self.f_param_length]

            # последний байт - количество параметров (в случае Service Function)
            # или - размер массива параметров в байтах (в случае Basic Function)
            self.f_check = data.pop()
            expected = len(self.f_params) if f_type == 'service' else self.f_param_length
            if self.f_check != expected:
                func_by_id = FUNC_TYPES[self.f_type]
                logger.warning(f"Function {self.f_id} ({func_by_id[self.f_id][0]}). "
                               f"Expected num of params:{expected} vs check_field:{self.f_check}")

            # предпоследний байт = FF, если размер массива параметров- нечетное число.
            # иногда вмеcто FF бывает 00 - непонятно почему
            if self.f_param_length % 2 != 0:
                self.f_dummy_byte = data.pop()
                if self.f_dummy_byte != 0xFF:
                    func_by_id = FUNC_TYPES[self.f_type]
                    logger.warning(f"Function {self.f_id} ({func_by_id[self.f_id][0]}). "
                                   f"Dummy byte FF expected, but {hex(self.f_dummy_byte)} found")
            else:
                self.f_dummy_byte = None

            if len(data) > 0:
                func_by_id = FUNC_TYPES[self.f_type]
                logger.warning(f"Function {self.f_id} ({func_by_id[self.f_id][0]}). "
                               f"Excessive bytes:"
                               f"{' '.join('0x{:02x}'.format(b) for b in data)}")

        except:
            logger.error(f"Error parsing function")

    def full_info(self):
        """ Detailed info about function in 1 line:
        - Function name and function parameters ({parameter_name : parameter_value, ...})
        """
        func_by_id = FUNC_TYPES[self.f_type]
        print(f'{func_by_id[self.f_id][0]}  {self.f_params}')

    def to_bytes(self):
        """ Creates bytearray (bin data of function) """
        result = bytearray()
        result.extend(int.to_bytes(self.f_id, length=1, byteorder='big'))
        result.extend(int.to_bytes(self.f_length, length=1, byteorder='big'))
        result.extend(int.to_bytes(self.f_param_mask, length=2, byteorder='big'))
        result.extend(int.to_bytes(self.f_param_length, length=1, byteorder='big'))
        result.extend(self.f_params_raw)
        if self.f_dummy_byte or self.f_dummy_byte == 0:
            result.extend(int.to_bytes(self.f_dummy_byte, length=1, byteorder='big'))
        result.extend(int.to_bytes(self.f_check, length=1, byteorder='big'))
        return result

    def to_string(self):
        """ Detailed info about function in 1 string:
        - Function name and function parameters ({parameter_name : parameter_value, ...})
        """
        func_by_id = FUNC_TYPES[self.f_type]
        result_string = f"{func_by_id[self.f_id][0]}  {self.f_params}"
        if self.f_add_bytes:
            result_string += ' + {' + ' '.join('0x{:02x}'.format(b) for b in self.f_add_bytes) + '}'
        return result_string
