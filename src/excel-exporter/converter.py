# 创建一个全局字典，用于存储转换器类型
converter_registry = {}

# 定义装饰器函数
def register_converter(type_name):
    def decorator(converter_class):
        converter_registry[type_name] = converter_class
        return converter_class
    return decorator

class Converter:
    def convert(self, value):
        raise NotImplementedError("convert方法未实现")

@register_converter('string')
class StringConverter(Converter):
    def convert(self, value):
        return str(value)

@register_converter('int')
class IntConverter(Converter):
    def convert(self, value):
        return int(value)

@register_converter('float')
class FloatConverter(Converter):
    def convert(self, value):
        return float(value)

@register_converter('bool')
class BoolConverter(Converter):
    def convert(self, value):
        return bool(value)

@register_converter('list')
class ListConverter(Converter):
    def __init__(self, sep=',') -> None:
        self.sep = sep

    def convert(self, value):
        return value.split(self.sep)

# 添加一个辅助函数，用于根据类型名称获取转换器实例
def get_converter(type_name, *args, **kwargs):
    if type_name not in converter_registry:
        raise ValueError(f"未找到类型为 {type_name} 的转换器")
    return converter_registry[type_name](*args, **kwargs)


