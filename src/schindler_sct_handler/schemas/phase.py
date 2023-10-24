import logging
from .if_then_block import IfThenBlock
from ..sct_utils.sct_read import chunk

logger = logging.getLogger('sct_validator')


class Phase:
    def __init__(self, data):
        try:
            self.phase_length = (data.pop(0) << 8) | data.pop(0)    # Байт 0 и 1 - длина фазы в байтах
            self.phase_name = bytes(data[0:12]).decode("utf-8")     # Байты 2...13 - название фазы
            del data[0:12]
            self.phase_block = IfThenBlock(data, 'service')
            self.used_cbms = self.phase_block.used_cbms

            if len(data) > 0:
                logger.warning(f"Excessive bytes in phase {self.phase_name}:"
                               f"{' '.join('0x{:02x}'.format(b) for b in data)}")

        except:
            logger.error(f"Error parsing service")

    def full_info(self):
        """ Detailed info about phase:
        - phase name
        - if-then-block of phase
        """
        print(f"\t\t  '{self.phase_name}'")
        self.phase_block.full_info()
        print("\n")

    def to_bytes(self):
        """ Creates bytearray (bin data of phase) """
        result = bytearray()
        result.extend(int.to_bytes(self.phase_length, length=2, byteorder='big'))
        result.extend(bytes(self.phase_name, 'utf-8'))
        result.extend(self.phase_block.to_bytes())
        return result

    def to_text(self):
        """ phase data in text """
        return {'phase_name': self.phase_name, 'phase_text': self.phase_block.to_text()}

def create_phases(data_block):
    """ Creates:
     - list of Phases from data_block
     - list of CBMs which are used in Phases
    """
    phases = []
    cbms = []
    for j in range(number_of_phases := chunk(data_block)):
        phase_length = (data_block[0] << 8) | data_block[1]
        phase = Phase(data_block[0:phase_length])
        del data_block[0:phase_length]
        phases.append(phase)
        cbms.extend(phase.used_cbms)
    return phases, cbms
