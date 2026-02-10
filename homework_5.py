import colorama
import inspect
for method in dir(colorama):
    print(method)
print(inspect.ismodule(colorama)) # перевіряє чи є colorama модулем
print(inspect.isclass(colorama))# перевіряє чи є colorama класом
print(inspect.isfunction(colorama)) # перевіряє, чи є colorama функцією
print(type(colorama))# показує тип об'єкта (в даному випадку бібліотека colorama)
print(hasattr(colorama, 'reverse')) # перевіряє чи має colorama(модуль) атрибут 'reverse'
print(getattr(colorama, 'reverse', None)) # намагається отримати атрибут 'reverse'