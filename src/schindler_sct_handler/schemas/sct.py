import logging
from .sector import Sector
from ..sct_utils.sct_read import chunk
from ..sct_utils.sct_logger import MessageHandler

FileSignatures = {
    0xFC: "SCT",
    0xF5: "Single Service"
}

logger = logging.getLogger('sct_validator')
logger.setLevel(logging.INFO)


class SCT:
    def __init__(self, data):
        self.message_handler = MessageHandler()
        message_formatter = logging.Formatter('%(asctime)s;%(levelname)s;%(message)s')
        self.message_handler.setFormatter(message_formatter)
        logger.addHandler(self.message_handler)

        self.sectors = []
        self.signature = data.pop(0)

        if self.signature in FileSignatures:
            logger.info(f"{FileSignatures[self.signature]} File detected")
        else:
            logger.critical(f"Unknown File Type Detected ({hex(self.signature)})")
            raise Exception(f"Unknown File Type Detected ({hex(self.signature)})")

        while True:
            try:
                lft_number = data.pop(0)
                logger.info(f"Sector/lift {lft_number} detected")
            except IndexError:
                logger.info("End of file reached")
                break

            try:
                size = chunk(data, byteorder="little") + 1  # The size of sector, and 1 byte with checksum
                self.sectors.append(Sector(lft_number, size, data[0:size]))
                del data[0:size]

            except IndexError:
                logger.error("Premature end of file reached")
                break

    def short_info(self):
        """ Prints short info about each sector """
        for sector in self.sectors:
            sector.short_info()

    def full_info(self):
        """ Prints full info about each sector """
        for sector in self.sectors:
            sector.full_info()

    def to_text(self):
        """ Make strings with full info about each sector """
        return {
            'sectors': [sector.to_text() for sector in self.sectors],
            'log': self.message_handler.log
        }
