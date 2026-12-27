"""Small fixed test doubles for testing lessons."""
import ast
import json
import unittest

TABLES = {
    1: [(("FAILED PASSWORD",),True),(("Accepted password",),False),(("",),False)],
    2: [((2,"+",3),5),((2,"-",3),-1)],
    3: [((59,),False),((60,),True),((61,),True)],
    4: [((0,),ValueError),((-1,),ValueError),((1,),1)],
    5: [(("failed password",),True),(("FAILED PASSWORD",),True),
        (("Failed Password",),True),(("ok",),False)],
    9: [((0,60),True),((0,61),False)],
}


def double(number, fault):
    def target(*args):
        if number in TABLES:
            if number == 9:
                args = (args[0],args[1]())
            for index, (inputs,answer) in enumerate(TABLES[number]):
                if args == inputs:
                    if fault == index:
                        return not answer if isinstance(answer,bool) else 99
                    if answer is ValueError:
                        raise ValueError
                    return answer
        elif number == 6:
            class Fixture:
                def __init__(self):
                    self.items = ["unexpected"] if fault == 0 else []

                def add(self,item):
                    if fault != 1:
                        self.items.append(item)
            return Fixture()
        elif number == 7:
            path, = args
            if not path.exists():
                if fault == 0:
                    return []
                raise FileNotFoundError
            text = path.read_text(encoding="utf8")
            if not text:
                return [""] if fault == 1 else []
            if text.splitlines() == ["Zoë"]:
                return ["Zoe"] if fault == 2 else ["Zoë"]
        elif number == 8:
            message, send = args
            if message == "failed password":
                if fault != 0:
                    send(message)
                if fault == 2:
                    send(message)
                return
            if message == "ok":
                if fault == 1:
                    send(message)
                return
        elif number == 10:
            source, report = args
            lines = source.read_text(encoding="utf8").splitlines()
            if lines == ["A failed password","B failed password"]:
                data = {"A":1,"B":2 if fault == 0 else 1}
            elif not lines:
                data = {"A":1} if fault == 1 else {}
            else:
                raise ValueError("Use the specified log lines")
            report.write_text(json.dumps(data),encoding="utf8")
            return
        raise ValueError("Use the exact inputs in the grading contract")
    return target


def run(m, number, fault):
    m.target = double(number, fault)
    if number == 1:
        try:
            m.check(m.target)
        except AssertionError:
            return False
        return True
    result = unittest.TestResult()
    suite = unittest.defaultTestLoader.loadTestsFromModule(m)
    suite.run(result)
    if result.errors:
        raise AssertionError(result.errors[0][1].strip().splitlines()[-1])
    if not result.testsRun or result.skipped:
        raise AssertionError("Define runnable unittest tests without skips")
    return result.wasSuccessful()


def challenges(m, number, path):
    tree = ast.parse(path.read_bytes())
    if number == 1:
        yield "three assertions", lambda: sum(isinstance(n,ast.Assert) for n in ast.walk(tree)) >= 3
    if number == 5:
        yield "subtests", lambda: any(getattr(n,"attr","")=="subTest" for n in ast.walk(tree))
    if number == 6:
        yield "fixture", lambda: any(getattr(n,"name","")=="setUp" for n in ast.walk(tree))
        yield "separate tests", lambda: unittest.defaultTestLoader.loadTestsFromModule(m).countTestCases() >= 2
    yield "expected behavior", lambda: run(m, number, None)
    count = len(TABLES[number]) if number in TABLES else {6:2,7:3,8:3,10:2}[number]
    for i in range(count):
        yield f"detect incorrect behavior #{i+1}", lambda i=i: not run(m,number,i)
