"""溫度單位轉換器 v4（feature/new-function）：加入絕對零度輸入驗證。"""

SAMPLES_C = [-40, 0, 25, 37, 100]
SAMPLES_F = [-40, 32, 77, 98.6, 212]

# 各溫標的絕對零度：物理上不存在比它更低的溫度
ABSOLUTE_ZERO = {"C": -273.15, "F": -459.67, "K": 0.0}


def check_temperature(value, unit):
    """若溫度低於該溫標的絕對零度，丟出 ValueError。"""
    if value < ABSOLUTE_ZERO[unit]:
        raise ValueError(f"{value} {unit} 低於絕對零度 {ABSOLUTE_ZERO[unit]} {unit}")


def celsius_to_fahrenheit(celsius):
    """攝氏轉華氏：F = C × 9/5 + 32"""
    check_temperature(celsius, "C")
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """華氏轉攝氏：C = (F − 32) × 5/9"""
    check_temperature(fahrenheit, "F")
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius):
    """攝氏轉克氏：K = C + 273.15"""
    check_temperature(celsius, "C")
    return celsius + 273.15


def kelvin_to_celsius(kelvin):
    """克氏轉攝氏：C = K − 273.15"""
    check_temperature(kelvin, "K")
    return kelvin - 273.15


if __name__ == "__main__":
    print("=== 攝氏 → 華氏 ===")
    for c in SAMPLES_C:
        print(f"{c:>8.2f} °C = {celsius_to_fahrenheit(c):>8.2f} °F")

    print("=== 華氏 → 攝氏 ===")
    for f in SAMPLES_F:
        print(f"{f:>8.2f} °F = {fahrenheit_to_celsius(f):>8.2f} °C")

    print("=== 攝氏 → 克氏 ===")
    for c in SAMPLES_C:
        print(f"{c:>8.2f} °C = {celsius_to_kelvin(c):>8.2f} K")

    print("=== 輸入驗證 ===")
    try:
        celsius_to_kelvin(-300)
    except ValueError as error:
        print(f"輸入錯誤：{error}")
