import logging


class MessageHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        self.log = []

    def emit(self, record):
        log_entry = self.format(record)
        self.log.append(log_entry.split(";"))
