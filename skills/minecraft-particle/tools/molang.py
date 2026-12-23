"""MoLang subset used by Bedrock particle files. Trigonometry is in degrees."""
import math
import re

TOKEN = re.compile(r"\s*(?:(\d+\.?\d*(?:e[+-]?\d+)?|\.\d+)f?|([a-z_][\w.]*)|(\?\?|&&|\|\||[<>=!]=|[-+*/(){}?:;,<>=!]))")
ALIASES = {"v": "variable", "t": "temp", "q": "query", "c": "context"}
FUNCTIONS = {
    "abs": abs,
    "ceil": math.ceil,
    "clamp": lambda x, low, high: max(low, min(high, x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "exp": math.exp,
    "floor": math.floor,
    "inverse_lerp": lambda a, b, x: (x - a) / (b - a),
    "lerp": lambda a, b, t: a + (b - a) * t,
    "ln": math.log,
    "max": max,
    "min": min,
    "mod": math.fmod,
    "pow": pow,
    "round": lambda x: math.floor(x + 0.5),
    "sin": lambda x: math.sin(math.radians(x)),
    "sqrt": math.sqrt,
    "trunc": math.trunc,
}
COMPARE = {
    "<": lambda a, b: a < b,
    ">": lambda a, b: a > b,
    "<=": lambda a, b: a <= b,
    ">=": lambda a, b: a >= b,
    "==": lambda a, b: a == b,
    "!=": lambda a, b: a != b,
}


class MolangError(ValueError):
    pass


class Return(Exception):
    pass


def canonical(name):
    head, _, tail = name.partition(".")
    return f"{ALIASES.get(head, head)}.{tail}" if tail else head


def tokenize(source):
    tokens, position, text = [], 0, source.lower().rstrip()
    while position < len(text):
        match = TOKEN.match(text, position)
        if not match:
            raise MolangError(f"unexpected {text[position:]!r} in {source!r}")
        number, name, symbol = match.groups()
        tokens.append(float(number) if number else canonical(name) if name else symbol)
        position = match.end()
    return tokens


class Parser:
    def __init__(self, source):
        self.source, self.tokens, self.index = source, tokenize(source), 0

    def peek(self):
        return self.tokens[self.index] if self.index < len(self.tokens) else None

    def take(self, expected=None):
        token = self.peek()
        if token is None or (expected is not None and token != expected):
            raise MolangError(f"expected {expected!r}, got {token!r} in {self.source!r}")
        self.index += 1
        return token

    def accept(self, *symbols):
        if self.peek() in symbols:
            return self.take()
        return None

    def program(self):
        complex_expression = ";" in self.tokens or "=" in self.tokens
        body = self.statements(None)

        def run(env):
            try:
                value = body(env)
                return 0.0 if complex_expression else value
            except Return as result:
                return result.args[0]

        return run

    def statements(self, end):
        parsed = []
        while self.peek() != end:
            if not self.accept(";"):
                parsed.append(self.statement())
                if self.peek() != end:
                    self.take(";")

        def run(env):
            result = 0.0
            for statement in parsed:
                result = statement(env)
            return result

        return run

    def statement(self):
        if self.accept("return"):
            value = self.ternary()

            def leave(env):
                raise Return(value(env))

            return leave
        if self.index + 1 < len(self.tokens) and self.tokens[self.index + 1] == "=":
            name = self.take()
            self.take("=")
            value = self.ternary()

            def assign(env):
                target = env.temps if name.startswith("temp.") else env.values
                target[name] = value(env)
                return 0.0

            return assign
        return self.ternary()

    def ternary(self):
        condition = self.coalesce()
        if not self.accept("?"):
            return condition
        yes = self.ternary()
        no = self.ternary() if self.accept(":") else lambda env: 0.0
        return lambda env: yes(env) if condition(env) else no(env)

    def coalesce(self):
        left = self.either()
        while self.accept("??"):
            first, second = left, self.either()

            def fallback(env, first=first, second=second):
                try:
                    return first(env)
                except KeyError:
                    return second(env)

            left = fallback
        return left

    def either(self):
        left = self.both()
        while self.accept("||"):
            left = (lambda a, b: lambda env: float(bool(a(env)) or bool(b(env))))(left, self.both())
        return left

    def both(self):
        left = self.comparison()
        while self.accept("&&"):
            left = (lambda a, b: lambda env: float(bool(a(env)) and bool(b(env))))(left, self.comparison())
        return left

    def comparison(self):
        left = self.sum()
        while (symbol := self.accept(*COMPARE)) is not None:
            left = (lambda op, a, b: lambda env: float(op(a(env), b(env))))(COMPARE[symbol], left, self.sum())
        return left

    def sum(self):
        left = self.product()
        while (symbol := self.accept("+", "-")) is not None:
            sign = 1 if symbol == "+" else -1
            left = (lambda s, a, b: lambda env: a(env) + s * b(env))(sign, left, self.product())
        return left

    def product(self):
        left = self.unary()
        while (symbol := self.accept("*", "/")) is not None:
            right = self.unary()
            if symbol == "*":
                left = (lambda a, b: lambda env: a(env) * b(env))(left, right)
            else:
                left = (lambda a, b: lambda env: a(env) / (b(env) or math.inf))(left, right)
        return left

    def unary(self):
        if self.accept("-"):
            value = self.unary()
            return lambda env: -value(env)
        if self.accept("!"):
            value = self.unary()
            return lambda env: float(not value(env))
        return self.atom()

    def atom(self):
        token = self.take()
        if isinstance(token, float):
            return lambda env: token
        if token == "(":
            value = self.statement()
            self.take(")")
            return value
        if token == "{":
            body = self.statements("}")
            self.take("}")
            return body
        if token in ("true", "false"):
            return lambda env: float(token == "true")
        if token.startswith("math."):
            return self.call(token[5:])
        if not token[0].isalpha():
            raise MolangError(f"unexpected {token!r} in {self.source!r}")
        if self.peek() == "(":
            raise MolangError(f"{token} cannot be previewed in {self.source!r}")
        return lambda env: env[token]

    def call(self, name):
        if name == "pi":
            return lambda env: math.pi
        self.take("(")
        arguments = [self.ternary()]
        while self.accept(","):
            arguments.append(self.ternary())
        self.take(")")
        if name == "random":
            low, high = arguments
            return lambda env: env.rng.uniform(low(env), high(env))
        if name == "random_integer":
            low, high = arguments
            return lambda env: env.rng.randint(int(low(env)), int(high(env)))
        if name not in FUNCTIONS:
            raise MolangError(f"math.{name} is not supported in {self.source!r}")
        return lambda env: FUNCTIONS[name](*(argument(env) for argument in arguments))


class Env:
    """Variables visible to one expression. Lookups fall through to curves, then to the parent emitter."""

    def __init__(self, rng, parent=None, curves=None):
        self.temps = {}
        self.rng, self.parent, self.curves, self.values = rng, parent, curves or {}, {}

    def __getitem__(self, name):
        if name.startswith("temp."):
            return self.temps[name]
        if name in self.values:
            return self.values[name]
        if name in self.curves:
            return self.curves[name](self)
        if self.parent is not None:
            return self.parent[name]
        raise KeyError(name)


_cache = {}


def evaluate(value, env):
    if isinstance(value, bool):
        return float(value)
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, dict):
        value = value["expression"]
    if value not in _cache:
        _cache[value] = Parser(value).program(), bool(re.search(r"\b(?:t|temp)\.", value, re.I))
    run, uses_temps = _cache[value]
    if not uses_temps:
        return float(run(env))
    previous, env.temps = env.temps, {}
    try:
        return float(run(env))
    finally:
        env.temps = previous
