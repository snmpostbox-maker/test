import logging
from .if_then_block import IfThenBlock
from .phase import create_phases
from ..dictionaries.section_identification import *
from ..sct_utils.sct_checks import check_tab_id
from ..sct_utils.sct_read import chunk

logger = logging.getLogger('sct_validator')


class Service:
    def __init__(self, data):
        try:
            # Байт  0 и  1: ID режима
            # Байт  2 и  3: вектор на HEAD режима
            # Байт  4 и  5: вектор на ACTIVATION режима
            # Байт  6 и  7: вектор на DEACTIVATION режима
            # Байт  8 и  9: вектор на PHASES режима
            # Байт 10 и 11: вектор на ASYNC_PHASES режима
            self.service_id = (data.pop(0) << 8) | data.pop(0)
            self.offset_SER_HEAD_ID = (data.pop(0) << 8) | data.pop(0)
            self.offset_SER_ACTIV_COND_ID = (data.pop(0) << 8) | data.pop(0)
            self.offset_SER_DEACTIV_COND_ID = (data.pop(0) << 8) | data.pop(0)
            self.offset_LFT_PHASE_ID = (data.pop(0) << 8) | data.pop(0)
            self.offset_LFT_ACTIV_ASYNC_ID = (data.pop(0) << 8) | data.pop(0)

            if len(data) > 0:
                logger.warning(f"Excessive bytes in service {self.service_id}:"
                               f"{' '.join('0x{:02x}'.format(b) for b in data)}")

        except Exception:
            logger.error(f"Error parsing service")

        self.service_name = ""
        self.service_priority = 0
        self.service_activation = None
        self.service_deactivation = None
        self.service_phase = None
        self.service_async = None
        self.used_cbms = []

    def saturate(self, data):
        """ Service initially created only with generic data (offsets)
            This function "saturates" service with main data from data block
            Also it provides checks for tab ids
        """
        check_tab_id(chunk(data), SER_HEAD_ID)
        if chunk(data) != self.service_id:
            logger.error(f"Wrong service id {self.service_id}")

        self.service_priority = chunk(data)
        self.service_name = bytes(data[0:12]).decode("utf-8")
        del data[0:12]

        check_tab_id(chunk(data), SER_ACTIV_COND_ID)
        block_size = self.offset_SER_DEACTIV_COND_ID - self.offset_SER_ACTIV_COND_ID
        self.service_activation = IfThenBlock(data[0:block_size], 'service')
        del data[0:block_size]

        check_tab_id(chunk(data), SER_DEACTIV_COND_ID)
        block_size = self.offset_LFT_PHASE_ID - self.offset_SER_DEACTIV_COND_ID
        self.service_deactivation = IfThenBlock(data[0:block_size], 'service')
        del data[0:block_size]

        check_tab_id(chunk(data), LFT_PHASE_ID)
        self.service_phase, self.used_cbms = create_phases(data)

        check_tab_id(chunk(data), LFT_ACTIV_ASYNC_ID)
        self.service_async, cbms = create_phases(data)
        self.used_cbms.extend(cbms)

    def short_info(self):
        """ Service info in one line """
        print(f"{self.service_id:<5}{self.service_name:<16}{self.service_priority:<8}{self.used_cbms}")

    def full_info(self):
        """ Detailed info about service:
        - Activation (if-then-block)
        - Deactivation (if-then-block)
        - Phases (list of Phases)
        - Async phases (list of Phases)
        """
        print("\n"+"-"*50)
        self.short_info()
        print("-" * 50)
        print(f"\n\t\t 1. ACTIVATION "+40*"*")
        self.service_activation.full_info()
        print(f"\n\t\t 2. DEACTIVATION " + 40 * "*")
        self.service_deactivation.full_info()
        print(f"\n\t\t 3. PHASES " + 40 * "*")
        for phase in self.service_phase:
            phase.full_info()
        print(f"\n\t\t 4. ASYNC " + 40 * "*")
        for phase in self.service_async:
            phase.full_info()

    def to_bytes(self):
        """ Creates byte array of service """
        result = bytearray()
        result.extend(int.to_bytes(SER_HEAD_ID, length=2, byteorder='big'))
        result.extend(int.to_bytes(self.service_id, length=2, byteorder='big'))
        result.extend(int.to_bytes(self.service_priority, length=2, byteorder='big'))
        result.extend(bytes(self.service_name, 'utf-8'))

        result.extend(int.to_bytes(SER_ACTIV_COND_ID, length=2, byteorder='big'))
        result.extend(self.service_activation.to_bytes())

        result.extend(int.to_bytes(SER_DEACTIV_COND_ID, length=2, byteorder='big'))
        result.extend(self.service_deactivation.to_bytes())

        result.extend(int.to_bytes(LFT_PHASE_ID, length=2, byteorder='big'))
        result.extend(int.to_bytes(len(self.service_phase), length=2, byteorder='big'))
        for phase in self.service_phase:
            result.extend(phase.to_bytes())

        result.extend(int.to_bytes(LFT_ACTIV_ASYNC_ID, length=2, byteorder='big'))
        result.extend(int.to_bytes(len(self.service_async), length=2, byteorder='big'))
        for phase in self.service_async:
            result.extend(phase.to_bytes())

        return result

    def to_text(self):
        """ Text about service:
        - id, name, priority as string
        - used_cbms: list of ints
        - activation (dict with if-then_block)
        - deactivation (dict with if-then_block)
        - phases (list of Phases dicts)
        - async (list of Phases dicts)
        """
        return {
            'id': self.service_id,
            'name': self.service_name,
            'priority': self.service_priority,
            'used_cbms': [cbm for cbm in self.used_cbms],
            'activation': self.service_activation.to_text(),
            'deactivation': self.service_deactivation.to_text(),
            'phases': [phase.to_text() for phase in self.service_phase],
            'async': [phase.to_text() for phase in self.service_async]
        }
