"""
The use of types to indicate the type of values to be accepted. 
Example: Values passed as parameters can have type hints
"""
def get_full_name(first_name: str, last_name: str):
    full_name = first_name.title() + " " + last_name.title()
    return full_name


print(get_full_name("john", "doe"))

def get_name_with_age(name: str, age: int):
    name_with_age = name + " is this old: " + str(age)
    return name_with_age


def get_items(item_a: str, item_b: int, item_c: float, item_d: bool, item_e: bytes):
    return item_a, item_b, item_c, item_d, item_e


## Generic Types
"""
Those internal types in the square brackets are called "type parameters".

In this case, str is the type parameter passed to list.
"""
def process_items(items: list[str]):
    for item in items:
        print(item)


def process_items(items_t: tuple[int, int, str], items_s: set[bytes]):
    return items_t, items_s

    """
    This means:
            The variable items_t is a tuple with 3 items, an int, another int, and a str.
            The variable items_s is a set, and each of its items is of type bytes.
    """


"""
This means:
    The variable items_t is a tuple with 3 items, an int, another int, and a str.
    The variable items_s is a set, and each of its items is of type bytes.
"""
def process_items(prices: dict[str, float]):
    for item_name, item_price in prices.items():
        print(item_name)
        print(item_price)


"""
Union¶
You can declare that a variable can be any of several types, for example, an int or a str.

"""
def process_item(item: int | str):
    print(item)


"""
Possibly None¶
You can declare that a value could have a type, like str, but that it could also be None.

In Python 3.6 and above (including Python 3.10) you can declare it by importing and using Optional from the typing module.
"""
from typing import Optional


def say_hi(name: Optional[str] = None):
    if name is not None:
        print(f"Hey {name}!")
    else:
        print("Hello World")


"""
Classes as types¶
You can also declare a class as the type of a variable.

Let's
 say you have a class Person, with a name:
"""
class Person:
    def __init__(self, name: str):
        self.name = name


def get_person_name(one_person: Person):
    return one_person.name