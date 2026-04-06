from decimal import Decimal, getcontext, InvalidOperation

getcontext().prec = 20
# Speed of light
C = Decimal("299792458")

# Gravitational constant
G = Decimal("6.67430e-11")

# Solar mass
M_sun = Decimal("1.98847e30")


class Relativistic:
    """
    This class calculates time dilation according special relativity. It takes t which is dilated time (time of stationary observer), t0 which is proper time (time of moving observer), and v which is velocity as arugments.
    It has two methods; calculate_dilated_time() which obviously calculates dilated time given proper time and calculate_proper_time() which calculates proper time given dilated time.
    """

    def __init__(self, t=None, t0=None, v=None):

        # Ensure valid values
        if t == None and t0 == None and v == None:
            raise TypeError("Provide t or t0 and v values")
        elif t == None and t0 == None:
            raise TypeError("Provide t or t0 value")
        elif t != None and t0 != None:
            if v == None:
                raise TypeError("Provide t or t0 (not both) and v values")
            else:
                raise TypeError("Provide t or t0 value (not both)")
        elif v == None:
            raise TypeError("Provide v value")

        try:
            self.v = Decimal(str(v))
        except InvalidOperation:
            raise ValueError("Invalid v value")

        if self.v >= C:
            raise ZeroDivisionError("v must be less than the speed of light")

        if t == None:
            try:
                self.t = t
                self.t0 = Decimal(str(t0))
            except InvalidOperation:
                raise ValueError("Invalid t0 value")
        elif t0 == None:
            try:
                self.t = Decimal(str(t))
                self.t0 = t0
            except InvalidOperation:
                raise ValueError("Invalid t value")

    def __str__(self):
        return f"Time seen by stationary observer: {self.t} s\nTime in rest frame: {self.t0} s\nVelocity: {self.v} m/s"

    def calculate_dilated_time(self):
        if self.t0 == None:
            raise NameError("t0 is required for calculation")
        # Time dilation formula
        self.t = (
            Decimal(self.t0 / Decimal.sqrt(1 - (self.v**2) / (C**2)))
            .quantize(Decimal("1.000000000"))
            .normalize()
        )

    def calculate_proper_time(self):
        if self.t == None:
            raise NameError("t is required for calculation")
        # Time dilation formula
        self.t0 = (
            Decimal(self.t * Decimal.sqrt(1 - (self.v**2) / (C**2)))
            .quantize(Decimal("1.000000000"))
            .normalize()
        )

    # Dilated time attribute
    @property
    def t(self):
        return self._t

    @t.setter
    def t(self, t):
        self._t = t

    # Proper time attribute
    @property
    def t0(self):
        return self._t0

    @t0.setter
    def t0(self, t0):
        self._t0 = t0


class Gravitational:
    """
    This class calculates gravitational time dilation. It takes t which is dilated time (time of stationary observer), t0 which is proper time (time of moving observer), r which is radius, and m which is mass as arugments.
    It has two methods; calculate_dilated_time() which obviously calculates dilated time given proper time and calculate_proper_time() which calculates proper time given dilated time.
    """

    def __init__(self, t=None, t0=None, r=None, m=None):

        # Ensure valid values
        if t == None and t0 == None and r == None and m == None:
            raise TypeError("Provide t or t0, r, and m values")
        elif t == None and t0 == None:
            if r == None:
                raise TypeError("Provide t or t0 and r values")
            elif m == None:
                raise TypeError("Provide t or t0 and m values")
            else:
                raise TypeError("Provide t or t0 value")
        elif t != None and t0 != None:
            if r == None:
                raise TypeError("Provide t or t0 (not both) and r values")
            elif m == None:
                raise TypeError("Provide t or t0 (not both) and m values")
            else:
                raise TypeError("Provide t or t0 value (not both)")
        elif r == None:
            raise TypeError("Provide r value")
        elif m == None:
            raise TypeError("Provide m value")

        # Convert m and r
        try:
            self.r = Decimal(str(r)) * 1000
        except InvalidOperation:
            raise TypeError("Invalid r value")
        try:
            self.m = Decimal(str(m)) * M_sun
        except InvalidOperation:
            raise TypeError("Invalid m value")

        # Shwarzchild radius formula
        schwarzschild_radius = Decimal(2 * G * self.m) / Decimal(C**2)

        if self.r <= schwarzschild_radius:
            raise ArithmeticError("r is less than or equal the Schwarzchild radius")

        if t == None:
            try:
                self.t = t
                self.t0 = Decimal(str(t0))
            except InvalidOperation:
                raise ValueError("Invalid t0 value")
        elif t0 == None:
            try:
                self.t = Decimal(str(t))
                self.t0 = t0
            except InvalidOperation:
                raise ValueError("Invalid t value")

    def __str__(self):
        return f"Time seen by stationary observer: {self.t} s\nTime in rest frame: {self.t0} s\nRadius: {self.r / 1000} km\nMass: {self.m / M_sun} M"

    def calculate_dilated_time(self):
        if self.t0 == None:
            raise NameError("t0 is required for calculation")
        # Gravitational time dilation formula
        self.t = (
            Decimal(self.t0 / Decimal.sqrt(1 - (2 * G * self.m) / (self.r * C**2)))
            .quantize(Decimal("1.000000000"))
            .normalize()
        )

    def calculate_proper_time(self):
        if self.t == None:
            raise NameError("t is required for calculation")
        # Gravitational time dilation formula
        self.t0 = (
            Decimal(self.t * Decimal.sqrt(1 - (2 * G * self.m) / (self.r * C**2)))
            .quantize(Decimal("1.000000000"))
            .normalize()
        )

    # Dilated time attribute
    @property
    def t(self):
        return self._t

    @t.setter
    def t(self, t):
        self._t = t

    # Proper time attribute
    @property
    def t0(self):
        return self._t0

    @t0.setter
    def t0(self, t0):
        self._t0 = t0
