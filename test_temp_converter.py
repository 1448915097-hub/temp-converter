"""temp_converter 的自動化回歸測試：python -m unittest -v"""
import io
import unittest
from contextlib import redirect_stdout

from temp_converter import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    celsius_to_kelvin,
    kelvin_to_celsius,
    convert,
    main,
)


class TemperatureConverterTests(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(100), 212)
        self.assertAlmostEqual(celsius_to_fahrenheit(-40), -40)

    def test_fahrenheit_to_celsius(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(212), 100)
        self.assertAlmostEqual(fahrenheit_to_celsius(98.6), 37)

    def test_kelvin_round_trip(self):
        self.assertAlmostEqual(celsius_to_kelvin(0), 273.15)
        self.assertAlmostEqual(kelvin_to_celsius(273.15), 0)

    def test_convert_any_direction(self):
        self.assertEqual(convert(32, "F", "K"), 273.15)
        self.assertEqual(convert(300, "k", "c"), 26.85)

    def test_absolute_zero_boundary(self):
        self.assertEqual(convert(-459.67, "F", "K"), 0.0)

    def test_below_absolute_zero(self):
        with self.assertRaises(ValueError):
            convert(-300, "C", "K")

    def test_invalid_unit(self):
        with self.assertRaises(ValueError):
            convert(10, "C", "X")

    def test_non_numeric_input(self):
        with self.assertRaises(ValueError):
            convert("abc", "C", "F")

    def test_cli_output(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            exit_code = main(["100", "C", "F"])
        self.assertEqual(exit_code, 0)
        self.assertIn("= 212.0 °F", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
