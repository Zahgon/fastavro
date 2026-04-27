import json
from typing import IO, Any, Tuple, List

from .parser import Parser
from .symbols import (
    RecordStart,
    FieldStart,
    Boolean,
    Int,
    Null,
    String,
    Long,
    Float,
    Double,
    Bytes,
    FieldEnd,
    RecordEnd,
    Union,
    UnionEnd,
    MapStart,
    MapEnd,
    MapKeyMarker,
    Fixed,
    ArrayStart,
    ArrayEnd,
    Enum,
    ItemEnd,
)


class AvroJSONDecoder:
    """Decoder for the avro JSON format.

    NOTE: All attributes and methods on this class should be considered
    private.

    Parameters
    ----------
    fo
        File-like object to reader from

    """

    def __init__(self, fo: IO):
        self._fo = fo
        self._stack: List[Tuple[Any, str]] = []
        self._json_data = [json.loads(line.strip()) for line in fo]
        if self._json_data:
            self._current = self._json_data.pop(0)
            self.done = False
        else:
            self.done = True
        self._key = None

    def read_value(self, symbol):
        pass

    def _push(self):
        pass

    def _push_and_adjust(self, symbol=None):
        pass

    def _pop(self):
        pass

    def configure(self, schema, named_schemas):
        pass

    def do_action(self, action):
        pass

    def drain(self):
        pass

    def read_null(self):
        pass

    def read_boolean(self):
        pass

    def read_utf8(self, handle_unicode_errors="strict"):
        pass

    def read_bytes(self):
        pass

    def read_int(self):
        pass

    def read_long(self):
        pass

    def read_float(self):
        pass

    def read_double(self):
        pass

    def read_enum(self):
        pass

    def read_fixed(self, size):
        pass

    def read_map_start(self):
        pass

    def read_object_key(self, key):
        pass

    def iter_map(self):
        pass

    def read_map_end(self):
        pass

    def read_array_start(self):
        pass

    def read_array_end(self):
        pass

    def iter_array(self):
        pass

    def read_index(self):
        pass
