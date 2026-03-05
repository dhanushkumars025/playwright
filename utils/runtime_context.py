import pytest

class RuntimeContext:
    _data = {}

    @classmethod
    def set_value(cls, key, value):
        cls._data[key] = value

    @classmethod
    def get_value(cls, key):
        return cls._data.get(key)

    @classmethod
    def clear(cls):
        cls._data.clear()



        
# class RuntimeContext:
#     _data = {}

#     @classmethod
#     def set_value(cls, key, value):
#         cls._data[key] = value

#     @classmethod
#     def get_value(cls, key):
#         return cls._data.get(key)