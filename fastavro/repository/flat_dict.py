import json
from os import path

from .base import AbstractSchemaRepository, SchemaRepositoryError


class FlatDictRepository(AbstractSchemaRepository):
    def __init__(self, path):
        self.path = path
        self.file_ext = "avsc"

    def load(self, name):
        pass
