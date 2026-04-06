from helpers import Relativistic, Gravitational, C
from pytest import raises
from decimal import Decimal
from re import escape


def test_Relativistic_values():
    assert (
        str(Relativistic(t=1, v=1))
        == "Time seen by stationary observer: 1 s\nTime in rest frame: None s\nVelocity: 1 m/s"
    )
    assert (
        str(Relativistic(t0=0, v=0))
        == "Time seen by stationary observer: None s\nTime in rest frame: 0 s\nVelocity: 0 m/s"
    )
    assert (
        str(Relativistic(t=1, v=2))
        == "Time seen by stationary observer: 1 s\nTime in rest frame: None s\nVelocity: 2 m/s"
    )
    assert (
        str(Relativistic(t0=2, v=3))
        == "Time seen by stationary observer: None s\nTime in rest frame: 2 s\nVelocity: 3 m/s"
    )

    with raises(TypeError, match="Provide t or t0 and v values"):
        Relativistic()
    with raises(TypeError, match="Provide t or t0 value"):
        Relativistic(v=1)
    with raises(TypeError, match=escape("Provide t or t0 (not both) and v values")):
        Relativistic(t=1, t0=2)
    with raises(TypeError, match="Provide v value"):
        Relativistic(t=1)
    with raises(TypeError, match="Provide v value"):
        Relativistic(t0=1)
    with raises(TypeError, match=escape("Provide t or t0 value (not both)")):
        Relativistic(t=1, t0=1, v=1)
    with raises(ValueError, match="Invalid v value"):
        Relativistic(t=1, v="cat")
    with raises(ValueError, match="Invalid v value"):
        Relativistic(t0=1, v="cat")
    with raises(ZeroDivisionError, match="v must be less than the speed of light"):
        Relativistic(t=2, v=C)
    with raises(ZeroDivisionError, match="v must be less than the speed of light"):
        Relativistic(t=2, v=299792458)
    with raises(ValueError, match="Invalid t0 value"):
        Relativistic(t0="cat", v=1)
    with raises(ValueError, match="Invalid t value"):
        Relativistic(t="cat", v=1)


def test_calculate_dilated_time_SR():
    relativistic = Relativistic(t0=1, v=1)
    relativistic.calculate_dilated_time()
    assert relativistic.t == Decimal("1")
    assert (
        str(relativistic)
        == "Time seen by stationary observer: 1 s\nTime in rest frame: 1 s\nVelocity: 1 m/s"
    )
    relativistic = Relativistic(t0=1, v=100000000)
    relativistic.calculate_dilated_time()
    assert relativistic.t == Decimal("1.060752")
    assert (
        str(relativistic)
        == "Time seen by stationary observer: 1.060752 s\nTime in rest frame: 1 s\nVelocity: 100000000 m/s"
    )
    relativistic = Relativistic(t0=60, v=299792457)
    relativistic.calculate_dilated_time()
    assert relativistic.t == Decimal("734592.693470143")
    assert (
        str(relativistic)
        == "Time seen by stationary observer: 734592.693470143 s\nTime in rest frame: 60 s\nVelocity: 299792457 m/s"
    )
    relativistic = Relativistic(t0=1, v=299792457)
    relativistic.calculate_dilated_time()
    assert relativistic.t == Decimal("12243.211557836")
    assert (
        str(relativistic)
        == "Time seen by stationary observer: 12243.211557836 s\nTime in rest frame: 1 s\nVelocity: 299792457 m/s"
    )

    with raises(NameError, match="t0 is required for calculation"):
        Relativistic(t=1, v=1).calculate_dilated_time()


def test_calculate_proper_time_SR():
    relativistic = Relativistic(t=1, v=1)
    relativistic.calculate_proper_time()
    assert relativistic.t0 == Decimal("1")
    assert (
        str(relativistic)
        == "Time seen by stationary observer: 1 s\nTime in rest frame: 1 s\nVelocity: 1 m/s"
    )
    relativistic = Relativistic(t=1, v=100000000)
    relativistic.calculate_proper_time()
    assert relativistic.t0 == Decimal("0.942727423")
    assert (
        str(relativistic)
        == "Time seen by stationary observer: 1 s\nTime in rest frame: 0.942727423 s\nVelocity: 100000000 m/s"
    )
    relativistic = Relativistic(t=60, v=299792457)
    relativistic.calculate_proper_time()
    assert relativistic.t0 == Decimal("0.004900675")
    assert (
        str(relativistic)
        == "Time seen by stationary observer: 60 s\nTime in rest frame: 0.004900675 s\nVelocity: 299792457 m/s"
    )
    relativistic = Relativistic(t=1, v=299792457)
    relativistic.calculate_proper_time()
    assert relativistic.t0 == Decimal("0.000081678")
    assert (
        str(relativistic)
        == "Time seen by stationary observer: 1 s\nTime in rest frame: 0.000081678 s\nVelocity: 299792457 m/s"
    )

    with raises(NameError, match="t is required for calculation"):
        Relativistic(t0=1, v=1).calculate_proper_time()


def test_Gravitational_values():
    assert (
        str(Gravitational(t=1, r=10, m=1))
        == "Time seen by stationary observer: 1 s\nTime in rest frame: None s\nRadius: 10 km\nMass: 1 M"
    )
    assert (
        str(Gravitational(t0=0, r=10, m=1))
        == "Time seen by stationary observer: None s\nTime in rest frame: 0 s\nRadius: 10 km\nMass: 1 M"
    )

    with raises(TypeError, match="Provide t or t0, r, and m values"):
        Gravitational()
    with raises(TypeError, match="Provide t or t0 and r values"):
        Gravitational(m=1)
    with raises(TypeError, match="Provide t or t0 and m values"):
        Gravitational(r=10)
    with raises(TypeError, match="Provide t or t0 value"):
        Gravitational(r=10, m=1)
    with raises(TypeError, match=escape("Provide t or t0 (not both) and r values")):
        Gravitational(t=1, t0=1, m=1)
    with raises(TypeError, match=escape("Provide t or t0 (not both) and m values")):
        Gravitational(t=1, t0=1, r=10)
    with raises(TypeError, match=escape("Provide t or t0 value (not both)")):
        Gravitational(t0=1, t=1, r=10, m=1)
    with raises(TypeError, match="Provide r value"):
        Gravitational(t=1, m=1)
    with raises(TypeError, match="Provide m value"):
        Gravitational(t0=1, r=10)
    with raises(
        ArithmeticError, match="r is less than or equal the Schwarzchild radius"
    ):
        Gravitational(t0=1, r=1, m=1)


def test_calculate_dilated_time_GR():
    gravitational = Gravitational(t0=1, r=3, m=1)
    gravitational.calculate_dilated_time()
    assert gravitational.t == Decimal("8.018356927")
    assert (
        str(gravitational)
        == "Time seen by stationary observer: 8.018356927 s\nTime in rest frame: 1 s\nRadius: 3 km\nMass: 1 M"
    )
    gravitational = Gravitational(t0=1, r=10, m=3)
    gravitational.calculate_dilated_time()
    assert gravitational.t == Decimal("2.961767961")
    assert (
        str(gravitational)
        == "Time seen by stationary observer: 2.961767961 s\nTime in rest frame: 1 s\nRadius: 10 km\nMass: 3 M"
    )
    gravitational = Gravitational(t0=60, r=10, m=3)
    gravitational.calculate_dilated_time()
    assert gravitational.t == Decimal("177.706077671")
    assert (
        str(gravitational)
        == "Time seen by stationary observer: 177.706077671 s\nTime in rest frame: 60 s\nRadius: 10 km\nMass: 3 M"
    )
    gravitational = Gravitational(t0=1, r=5000, m=1000)
    gravitational.calculate_dilated_time()
    assert gravitational.t == Decimal("1.563011184")
    assert (
        str(gravitational)
        == "Time seen by stationary observer: 1.563011184 s\nTime in rest frame: 1 s\nRadius: 5000 km\nMass: 1000 M"
    )

    with raises(NameError, match="t0 is required for calculation"):
        Gravitational(t=1, r=3, m=1).calculate_dilated_time()


def test_calculate_propertime_GR():
    gravitational = Gravitational(t=1, r=3, m=1)
    gravitational.calculate_proper_time()
    assert gravitational.t0 == Decimal("0.12471383")
    assert (
        str(gravitational)
        == "Time seen by stationary observer: 1 s\nTime in rest frame: 0.12471383 s\nRadius: 3 km\nMass: 1 M"
    )
    gravitational = Gravitational(t=1, r=10, m=3)
    gravitational.calculate_proper_time()
    assert gravitational.t0 == Decimal("0.337636173")
    assert (
        str(gravitational)
        == "Time seen by stationary observer: 1 s\nTime in rest frame: 0.337636173 s\nRadius: 10 km\nMass: 3 M"
    )
    gravitational = Gravitational(t=60, r=10, m=3)
    gravitational.calculate_proper_time()
    assert gravitational.t0 == Decimal("20.258170385")
    assert (
        str(gravitational)
        == "Time seen by stationary observer: 60 s\nTime in rest frame: 20.258170385 s\nRadius: 10 km\nMass: 3 M"
    )
    gravitational = Gravitational(t=1, r=5000, m=1000)
    gravitational.calculate_proper_time()
    assert gravitational.t0 == Decimal("0.639790687")
    assert (
        str(gravitational)
        == "Time seen by stationary observer: 1 s\nTime in rest frame: 0.639790687 s\nRadius: 5000 km\nMass: 1000 M"
    )

    with raises(NameError, match="t is required for calculation"):
        Gravitational(t0=1, r=3, m=1).calculate_proper_time()
