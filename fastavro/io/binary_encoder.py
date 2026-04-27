from struct import pack
from binascii import crc32


class BinaryEncoder:
    """Encoder for the avro binary format.

    NOTE: All attributes and methods on this class should be considered
    private.

    Parameters
    ----------
    fo: file-like
        Input stream

    """

    def __init__(self, fo):
        self._fo = fo

    def flush(self):
        pass

    def write_null(self):
        pass

    def write_boolean(self, datum):
        pass

    def write_int(self, datum):
        pass

    write_long = write_int

    def write_float(self, datum):
        pass

    def write_double(self, datum):
        pass

    def write_bytes(self, datum):
        pass

    def write_utf8(self, datum):
        pass

    def write_crc32(self, datum):
        pass

    def write_fixed(self, datum):
        pass

    def write_enum(self, index):
        pass

    def write_array_start(self):
        pass

    def write_item_count(self, length):
        pass

    def end_item(self):
        pass

    def write_array_end(self):
        pass

    def write_map_start(self):
        pass

    def write_map_end(self):
        pass

    def write_index(self, index, schema=None):
        pass
