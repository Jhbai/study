import builtins

orig_import = builtins.__import__

def my_import(name, *args, **kwargs):
    print(f"My hack in import：{name}")
    return orig_import(name, *args, **kwargs)

builtins.__import__ = my_import

import math # Here will print my hack
