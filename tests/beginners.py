"""Check the saved values, visible output and skills introduced in level one."""
import ast
from printed_lines import printed

VALUES = {
    1: dict(first_name="Alex", age=25, is_student=True),
    2: dict(quantity=3, price=4.50, product_code="003"),
    3: dict(first_name="Alex", age=25),
    4: dict(first_name="Alex", greeting="Hello, Alex!"),
    5: dict(tickets=17, people=5, share=3, leftover=2),
    6: dict(quantity_text="3", price_text="2.50", quantity=3, price=2.50, total=7.5),
    7: dict(score=60, pass_mark=60, higher=False, equal=True),
    8: dict(has_badge=True, has_ticket=False, main_access=False, backup_access=True),
    9: dict(score=59, result="retry"),
    10: dict(score=90, label="distinction"),
    11: dict(remaining=0),
    12: dict(total=45),
    13: dict(visits=[2, 0, 5], first_day=2, last_day=5),
    14: dict(visits=[2, 0, 5, 3], total=10, peak=5),
    15: dict(point=(4, 7), x=4, y=7),
    18: dict(result=False),
}
LINES = {
    3: ["Alex", "25"], 4: ["Hello, Alex!"], 10: ["distinction"],
    11: ["3", "2", "1"], 12: ["45"], 15: ["4 7"],
    16: ["Welcome!"], 17: ["Hello Alex"],
}
SKILLS = {
    4: (ast.FormattedValue, 1, "f-string with an inserted value"),
    5: (ast.BinOp, 1, "arithmetic using the ticket counts"),
    6: (ast.Call, 2, "numeric conversions"),
    7: (ast.Compare, 2, "two comparisons"),
    8: (ast.BoolOp, 2, "two Boolean operations"),
    9: (ast.If, 1, "if statement"),
    10: (ast.If, 2, "if and elif"),
    11: (ast.While, 1, "while loop"),
    12: (ast.For, 1, "for loop"),
    13: (ast.Subscript, 2, "read two list positions"),
    14: (ast.Call, 3, "append, sum and max"),
    19: (ast.Assert, 2, "two assertions"),
    20: (ast.Assert, 4, "four assertions"),
}


def check_value(module, name, expected):
    if not hasattr(module, name):
        raise AssertionError(f"Create a variable named {name} at the top level.")
    value = getattr(module, name)
    if type(value) is not type(expected) or value != expected:
        raise AssertionError(
            f"Expected {expected!r} ({type(expected).__name__}), "
            f"received {value!r} ({type(value).__name__})"
        )
    return True


def checks(module, number, tree, output):
    for name, expected in VALUES.get(number, {}).items():
        yield name, lambda n=name, e=expected: check_value(module, n, e)
    if number in LINES:
        lines = LINES[number]
        yield f"printed lines {lines!r}", lambda: output.splitlines() == lines
    if number in SKILLS:
        node, count, label = SKILLS[number]
        yield label, lambda: sum(isinstance(n, node) for n in ast.walk(tree)) >= count
    if number == 16:
        yield "welcome called separately", lambda: printed(module.welcome) == ["Welcome!"]
    if number == 17:
        yield "another name", lambda: printed(module.greet, "Jo") == ["Hello Jo"]
    if number == 18:
        yield "even and zero", lambda: all(module.is_even(n) is True for n in (0, -4, 8))
        yield "odd", lambda: module.is_even(7) is False
    if number == 19:
        yield "age increases by one", lambda: [module.next_year(n) for n in (19, 0, 6)] == [20, 1, 7]
    if number == 20:
        for op, expected in zip("+-*/", [7, -1, 12, 0.75]):
            yield f"operator {op}", lambda o=op, e=expected: module.calculate(3, o, 4) == e

