import logging

logger = logging.getLogger('sct_validator')


def check_tab_id(read_tab_id, expected_tab_id):
    if read_tab_id != expected_tab_id:
        logger.error(f"Tab {hex(expected_tab_id)} was expected, but {hex(read_tab_id)} was found")
        raise Exception(f"Error in tab {hex(expected_tab_id)}")


def check_offset(data, offset, expected_data):
    read_data = (data[offset] << 8) | data[offset + 1]
    if read_data != expected_data:
        logger.error(f"Wrong offset, {hex(expected_data)} was expected, but {hex(read_data)} was found")
