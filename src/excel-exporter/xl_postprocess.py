import os
import importlib.util

# 全局字典，用于存储所有的after_process函数
after_xl_convert_func = {}

# 装饰器函数，用于注册after_process函数
def after_xl_convert(excel_name=None):
    def decorator(func):
        if(excel_name in after_xl_convert_func):
            raise ValueError(f"已有 '{excel_name}' 的后处理")
        after_xl_convert_func[excel_name] = func
        return func
    return decorator

def get_after_xl_convert_func(excel_name):
    print(excel_name, after_xl_convert_func)
    if excel_name in after_xl_convert_func:
        return after_xl_convert_func[excel_name]
    else:
        return None



def import_postprocess(path):
    """
    导入指定路径下的所有py文件
    :param path: 要导入py文件的路径
    """
    if not os.path.isdir(path):
        return
    
    for filename in os.listdir(path):
        if filename.endswith('.py') and filename != '__init__.py':
            module_name = filename[:-3]
            file_path = os.path.join(path, filename)
            spec = importlib.util.spec_from_file_location(module_name, file_path)
            if spec and spec.loader:
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
