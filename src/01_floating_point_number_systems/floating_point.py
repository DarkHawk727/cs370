class FloatingPoint:
    def __init__(self, val: float, b: int, t: int, L: int, U: int) -> None: 
        self.b = b  # base
        self.t = t  # number of digits in mantissa
        self.L = L  # lower exponent bound
        self.U = U  # upper exponent bound
        self.val = float(val, )
        pass

    def __add__(self, other):
        pass

    def __sub__(self, other):
        pass

    def __mul__(self, other):   
        pass

    def __truediv__(self, other):
        pass

    def __repr__(self):
        pass

    def round(self):
        pass