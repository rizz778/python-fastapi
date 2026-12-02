#class Attributes
# variables defined outside __init__ are class attributes and belong to a class

class Ticket:
    base_fee = 50       # Class attribute (shared constant)
    _counter = 0        # Class attribute (shared state across all Tickets)

    def __init__(self, buyer):
        Ticket._counter += 1          # Always mutate via ClassName, NOT self!
        self.ticket_id = Ticket._counter
        self.buyer = buyer            # Instance attribute (unique per object)


# Reading self.base_fee falls back to Ticket.base_fee if the object doesn't have its own base_fee.
# Never write self._counter += 1 to update a class counter—that silently creates a brand-new instance attribute on self and leaves Ticket._counter unchanged! Always write Ticket._counter += 1 (or cls._counter += 1 inside a @classmethod).


# @classmethod — Methods That Receive the Class (cls)
# Python does not allow constructor overloading (you can't write two __init__ methods like in Java or C++). Instead, Python uses @classmethod for alternate constructors (factories) and class-level queries.

# A @classmethod receives cls (the class itself) as its first parameter instead of self:


# Python does not allow constructor overloading (you can't write two __init__ methods like in Java or C++). Instead, Python uses @classmethod for alternate constructors (factories) and class-level queries.

# A @classmethod receives cls (the class itself) as its first parameter instead of self:


class User:
    _total_users = 0

    def __init__(self, username, age):
        self.username = username
        self.age = age
        User._total_users += 1

    @classmethod
    def from_csv(cls, line):
        # Alternate constructor: User.from_csv("suvir,24")
        name, age_str = line.split(",")
        return cls(name.strip(), int(age_str))

    @classmethod
    def count(cls):
        return cls._total_users
    

u1 = User("asha", 22)
u2 = User.from_csv("suvir, 24")   # Calls __init__ via cls(...)
print(User.count())               # 2

# @staticmethod — Utility Helpers Inside a Class

  # A @staticmethod takes neither self nor cls. It's just a plain helper function grouped inside the class because it logically belongs to that domain:


class User:
    @staticmethod
    def is_valid_username(username):
        return len(username.strip()) >= 3 and " " not in username.strip()
print(User.is_valid_username("suvir"))   # True (no User object needed!)