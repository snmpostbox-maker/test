import logging
from .service import Service
from .cbm import CBM
from ..dictionaries.section_identification import *
from ..sct_utils.sct_checks import check_tab_id, check_offset
from ..sct_utils.sct_crc import calc_checksum
from ..sct_utils.sct_read import chunk

logger = logging.getLogger('sct_validator')


class Sector:
    def __init__(self, lft_number, sector_size, data_block):
        self.lft_number = lft_number
        self.sector_size = sector_size
        self.library_version = 0
        self.offset_CBM = 0
        self.lft_services = []
        self.grp_services = []
        self.cbm = []
        self.checksum = 0
        self.data_block = data_block

        if self.data_block:
            self.checksum = data_block.pop()
            calculated_checksum = calc_checksum(data_block)
            if calculated_checksum != self.checksum:
                logger.error(f"Wrong checksum: {hex(self.checksum)}, but {hex(calculated_checksum)} calculated")
            else:
                logger.info(f"Correct checksum: {hex(self.checksum)}")

            logger.info("Reading Service Vector Table...")
            self.read_svt(data_block)

            logger.info("Reading Services...")
            self.read_services(data_block)

            logger.info("Reading CBMs...")
            self.read_cbms(data_block)

            if data_block != b'':
                logger.warning(f"Excessive bytes in sector {self.lft_number}:"
                               f"{' '.join('0x{:02x}'.format(b) for b in data_block)}")

    def read_svt(self, data_block):
        """ Reads from data_block:
            - basic info from SVT_TAB_ID: library version & offset to CBM
            - offsets (vectors) to services from LFT_SVT_ID and GRP_SVT_ID
        """
        check_tab_id(chunk(data_block), SVT_TAB_ID)
        self.library_version = chunk(data_block)
        self.offset_CBM = chunk(data_block)
        tab_id = (self.data_block[self.offset_CBM - 2] << 8) | self.data_block[self.offset_CBM - 1]
        if tab_id != SBT_TAB_ID:
            logger.error(f"Wrong CBM offset")

        check_tab_id(chunk(data_block), LFT_SVT_ID)
        create_services(data_block, self.lft_services)

        check_tab_id(chunk(data_block), GRP_SVT_ID)
        create_services(data_block, self.grp_services)

        check_tab_id(chunk(data_block), END_SVT_TAB)

    def read_services(self, data_block):
        """ Reads from data_block:
            - full info about each lift service
            - full info about each group service
        """
        check_tab_id(chunk(data_block), SDT_LIFT_TAB_ID)
        for service in self.lft_services:
            service.saturate(data_block)
        for service in self.grp_services:
            service.saturate(data_block)
        check_tab_id(chunk(data_block), END_SDT_TAB)

    def read_cbms(self, data_block):
        """ Reads from data_block:
            - full info about each CBM
        """
        check_tab_id(chunk(data_block), SBT_TAB_ID)
        check_tab_id(chunk(data_block), CABIN_SOLL_TABLE_ID)

        while (cbm_id := chunk(data_block)) != CABIN_SOLL_TABLE_END:
            cbm_length = ((data_block[0] << 8) | data_block[1]) - 2
            self.cbm.append(CBM(cbm_id, data_block[0:cbm_length]))
            del data_block[0:cbm_length]

        check_tab_id(chunk(data_block), END_SBT_TAB)

    def short_info(self):
        """ Prints short info about:
            - lift services in sector
            - group services in sector
            - used CBMs in sector
        """
        if self.lft_services:
            print(f"LIFT {self.lft_number} Services (total = {len(self.lft_services)}):")
            print(f"{'Id':<5}{'Name':<16}{'Prio':<8}{'CBMs'}")
            print(f"-"*40)
            for service in self.lft_services:
                service.short_info()

        if self.grp_services:
            print(f"GROUP Services (total = {len(self.grp_services)}):")
            print(f"{'Id':<5}{'Name':<16}{'Prio':<8}{'CBMs'}")
            print(f"-"*40)
            for service in self.grp_services:
                service.short_info()

        if self.cbm:
            cbm_list = [cbm.cbm_id for cbm in self.cbm]
            print(f"\nCBMs (total = {len(self.cbm)}):\n{cbm_list}")

    def full_info(self):
        """ Prints FULL info about:
            - lift services in sector
            - group services in sector
            - used CBMs in sector
        """
        if self.lft_services:
            print("* LIFT Services *")
            for service in self.lft_services:
                service.full_info()

        if self.grp_services:
            print("* GROUP Services *")
            for service in self.grp_services:
                service.full_info()

        if self.cbm:
            print("* CBMs *")
            for cbm in self.cbm:
                cbm.full_info()

    def to_bytes(self):
        """ Creates byte array of sector """
        result = bytearray()
        result.extend(int.to_bytes(self.lft_number, length=1, byteorder='big'))  # Sector (Lift) number
        result.extend(int.to_bytes(self.sector_size, length=2, byteorder='little'))  # SECTOR SIZE - later
        result.extend(int.to_bytes(SVT_TAB_ID, length=2, byteorder='big'))  # SVT_TAB_ID
        result.extend(int.to_bytes(1, length=2, byteorder='big'))  # library_version=1
        result.extend(int.to_bytes(self.offset_CBM, length=2, byteorder='big'))  # CBM OFFSET will be written later

        result.extend(int.to_bytes(LFT_SVT_ID, length=2, byteorder='big'))  # LFT_SVT_ID
        quantity_lift_services = len(self.lft_services)
        result.extend(int.to_bytes(quantity_lift_services, length=2, byteorder='big'))  # q-ty of lift services
        for i in range(quantity_lift_services):
            service = self.lft_services[i]
            result.extend(int.to_bytes(service.service_id, length=2, byteorder='big'))  # VECTORS
            result.extend(int.to_bytes(service.offset_SER_HEAD_ID, length=2, byteorder='big'))  # VECTORS
            result.extend(int.to_bytes(service.offset_SER_ACTIV_COND_ID, length=2, byteorder='big'))
            result.extend(int.to_bytes(service.offset_SER_DEACTIV_COND_ID, length=2, byteorder='big'))
            result.extend(int.to_bytes(service.offset_LFT_PHASE_ID, length=2, byteorder='big'))
            result.extend(int.to_bytes(service.offset_LFT_ACTIV_ASYNC_ID, length=2, byteorder='big'))

        result.extend(int.to_bytes(GRP_SVT_ID, length=2, byteorder='big'))  # GRP_SVT_ID
        quantity_group_services = len(self.grp_services)
        result.extend(int.to_bytes(quantity_group_services, length=2, byteorder='big'))  # q-ty of group services
        result.extend(int.to_bytes(0, length=12 * quantity_group_services, byteorder='big'))  # VECTORS will be later

        result.extend(int.to_bytes(END_SVT_TAB, length=2, byteorder='big'))  # END_SVT_TAB

        result.extend(int.to_bytes(SDT_LIFT_TAB_ID, length=2, byteorder='big'))  # SDT_LIFT_TAB_ID
        for service in self.lft_services:
            result.extend(service.to_bytes())
        result.extend(int.to_bytes(END_SDT_TAB, length=2, byteorder='big'))  # END_SDT_TAB

        result.extend(int.to_bytes(SBT_TAB_ID, length=2, byteorder='big'))  # SBT_TAB_ID
        result.extend(int.to_bytes(CABIN_SOLL_TABLE_ID, length=2, byteorder='big'))  # CABIN_SOLL_TABLE_ID
        for cbm in self.cbm:
            result.extend(cbm.to_bytes())
        result.extend(int.to_bytes(CABIN_SOLL_TABLE_END, length=2, byteorder='big'))  # CABIN_SOLL_TABLE_END
        result.extend(int.to_bytes(END_SBT_TAB, length=2, byteorder='big'))  # END_SBT_TAB

        result.extend(int.to_bytes(self.checksum, length=1, byteorder='big'))  # checksum - later
        return result

    def to_text(self):
        """ Text data:
            - lift services in sector
            - group services in sector
            - used CBMs in sector
        """
        lft_services_strings = [service.to_text() for service in self.lft_services]
        grp_services_strings = [service.to_text() for service in self.grp_services]
        cbm_strings = [cbm.to_text() for cbm in self.cbm]
        used_cbm_strings = [cbm.to_text()["id"] for cbm in self.cbm]
        return {
            'sector': self.lft_number,
            'lift_services': lft_services_strings,
            'group_services': grp_services_strings,
            'cbms': dict((cbm['id'], cbm) for cbm in cbm_strings),
            'used_cbms': used_cbm_strings
        }


def create_services(data, services):
    """ Reads data block and
        Creates list of services, then
        Checks offsets
    """
    for i in range(quantity_of_services := chunk(data)):
        services.append(Service(data[0:12]))
        check_offset(data, services[i].offset_SER_HEAD_ID + 2, SER_HEAD_ID)
        check_offset(data, services[i].offset_SER_ACTIV_COND_ID + 4, SER_ACTIV_COND_ID)
        check_offset(data, services[i].offset_SER_DEACTIV_COND_ID + 6, SER_DEACTIV_COND_ID)
        check_offset(data, services[i].offset_LFT_PHASE_ID + 8, LFT_PHASE_ID)
        check_offset(data, services[i].offset_LFT_ACTIV_ASYNC_ID + 10, LFT_ACTIV_ASYNC_ID)
        del data[0:12]
