class Node:
    pass


class Condition(Node):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class Not(Node):
    def __init__(self, value):
        self.value = value


class And(Node):
    def __init__(self, left, right):
        self.left = left
        self.right = right


class Or(Node):
    def __init__(self, left, right):
        self.left = left
        self.right = right


class Action(Node):
    def __init__(self, name):
        self.name = name
class If(Node):
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body


class Else(Node):
    def __init__(self, body):
        self.body = body
