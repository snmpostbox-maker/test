def chunk(data_block, byteorder="big"):
    result = int.from_bytes(data_block[0:2], byteorder=byteorder)
    del data_block[0:2]
    return result