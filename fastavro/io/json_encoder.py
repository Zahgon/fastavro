import json
from typing import IO, List, Tuple, Any

from .parser import Parser
from .symbols import (
    Root,
    Boolean,
    Int,
    RecordStart,
    RecordEnd,
    FieldStart,
    FieldEnd,
    Null,
    String,
    Union,
    UnionEnd,
    Long,
    Float,
    Double,
    Bytes,
    MapStart,
    MapEnd,
    MapKeyMarker,
    Enum,
    Fixed,
    ArrayStart,
    ArrayEnd,
    ItemEnd,
)


class AvroJSONEncoder:
    """Encoder for the avro JSON format.

    NOTE: All attributes and methods on this class should be considered
    private.

    Parameters
    ----------
    fo
        Input stream
    write_union_type
        Determine whether to write the union type in the json message.

    """

    def __init__(self, fo: IO, *, write_union_type: bool = True):
        self._fo = fo
        self._stack: List[Tuple[Any, str]] = []
        self._current = None
        self._key = None
        self._records: List[Any] = []
        self._write_union_type = write_union_type

    def write_value(self, value):
        if isinstance(self._current, dict):
            if self._key:
                self._current[self._key] = value
            else:
                raise Exception("No key was set")
        elif isinstance(self._current, list):
            self._current.append(value)
        else:
            # If we aren't in a dict or a list then this must be a schema which
            # just has a single basic type
            self._records.append(value)

    def _push(self):
        pass

    def _pop(self):
        pass

    def write_buffer(self):
        # Newline separated
        pass

    def configure(self, schema, named_schemas):
        pass

    def flush(self):
        self._parser.flush()

    def do_action(self, action):
        pass

    def write_null(self):
        pass

    def write_boolean(self, value):
        pass

    def write_utf8(self, value):
        pass

    def write_int(self, value):
        pass

    def write_long(self, value):
        self._parser.advance(Long())
        self.write_value(value)

    def write_float(self, value):
        pass

    def write_double(self, value):
        pass

    def write_bytes(self, value):
        pass

    def write_enum(self, index):
        pass

    def write_fixed(self, value):
        pass

    def write_array_start(self):
        pass

    def write_item_count(self, length):
        pass

    def end_item(self):
        pass

    def write_array_end(self):
        pass

    def write_object_start(self):
        pass

    def write_object_key(self, key):
        pass

    def write_object_end(self):
        pass

    def write_map_start(self):
        pass

    def write_map_end(self):
        pass

    def write_index(self, index, schema):
        pass
