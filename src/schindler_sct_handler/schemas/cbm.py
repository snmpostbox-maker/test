import logging
from .function import read_functions

logger = logging.getLogger('sct_validator')


class CBM:
    def __init__(self, cbm_id, data):
        self.cbm_id = cbm_id
        self.cbm_length = 0
        self.cbm_events = []
        self.cbm_functions = []

        try:
            self.cbm_length = (data.pop(0) << 8) | data.pop(0)
            quantity_of_events = (data.pop(0) << 8) | data.pop(0)
            for i in range(quantity_of_events):
                self.cbm_events.append((data.pop(0), data.pop(0)))  # list of tuples (cbm_event, cbm_step)
            quantity_of_functions = (data.pop(0) << 8) | data.pop(0)
            self.cbm_functions = read_functions(data, quantity_of_functions, 'basic')

            if len(data) > 0:
                logger.warning(f"Excessive bytes in cbm {self.cbm_id}:"
                               f"{' '.join('0x{:02x}'.format(b) for b in data)}")

        except:
            logger.error(f"Error parsing cbm")

    def full_info(self):
        print(f"\t\tCBM № {self.cbm_id}")
        for event in self.cbm_events:
            print(f"\t\t\tOn Event {event[0]}, jump to step {event[1]}")
        print("\n\t\t\tSteps:")
        for i, function in enumerate(self.cbm_functions):
            print(f"\t\t\t{i}) ", end="")
            function.full_info()
        print("\n")

    def to_bytes(self):
        """ Creates byte array to be written in composed sct_file
        """
        result = bytearray()
        result.extend(int.to_bytes(self.cbm_id, length=2, byteorder='big'))
        result.extend(int.to_bytes(self.cbm_length, length=2, byteorder='big'))
        result.extend(int.to_bytes(len(self.cbm_events), length=2, byteorder='big'))
        for event_number, step_number in self.cbm_events:
            result.extend(int.to_bytes(event_number, length=1, byteorder='big'))
            result.extend(int.to_bytes(step_number, length=1, byteorder='big'))
        result.extend(int.to_bytes(len(self.cbm_functions), length=2, byteorder='big'))
        for function in self.cbm_functions:
            result.extend(function.to_bytes())
        return result

    def to_text(self):
        """ Text about cbm:
        - id as string
        - events: list of tuples (event, step)
        - steps: list of tuples (step, function in string)
        """
        return {
            'id': self.cbm_id,
            'events': [(event[0], event[1]) for event in self.cbm_events],
            'steps': [(i, function.to_string()) for i, function in enumerate(self.cbm_functions)]
        }
