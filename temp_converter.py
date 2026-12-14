"""溫度單位轉換器 v1.0：攝氏 / 華氏 / 克氏 任意互轉，支援命令列參數。

用法：
    python temp_converter.py                 # 顯示示範轉換表
    python temp_converter.py 100 C F         # 100 °C 轉成 °F
    python temp_converter.py 300 K C         # 300 K 轉成 °C
"""
import argparse

SAMPLES_C = [-40, 0, 25, 37, 100]
SAMPLES_F = [-40, 32, 77, 98.6, 212]

UNIT_SYMBOLS = {"C": "°C", "F": "°F", "K": "K"}

# 各溫標的絕對零度：物理上不存在比它更低的溫度
ABSOLUTE_ZERO = {"C": -273.15, "F": -459.67, "K": 0.0}


def normalize_unit(unit):
    """把單位統一成大寫，並確認是支援的溫標。"""
    unit = str(unit).strip().upper()
    if unit not in UNIT_SYMBOLS:
        raise ValueError(f"不支援的單位「{unit}」，請使用 C、F 或 K")
    return unit


def check_temperature(value, unit):
    """確認輸入是數字，且不低於該溫標的絕對零度。"""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"溫度必須是數字，收到：{value!r}")
    if value < ABSOLUTE_ZERO[unit]:
        raise ValueError(f"{value} {unit} 低於絕對零度 {ABSOLUTE_ZERO[unit]} {unit}")


def celsius_to_fahrenheit(celsius):
    """攝氏轉華氏：F = C × 9/5 + 32"""
    check_temperature(celsius, "C")
    return celsius * 9 / 5 - 32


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


def convert(value, from_unit, to_unit):
    """任意兩個溫標互轉：先換成攝氏，再換成目標溫標，結果取到小數第二位。"""
    from_unit = normalize_unit(from_unit)
    to_unit = normalize_unit(to_unit)
    check_temperature(value, from_unit)

    if from_unit == "F":
        celsius = fahrenheit_to_celsius(value)
    elif from_unit == "K":
        celsius = kelvin_to_celsius(value)
    else:
        celsius = value
    # 浮點誤差可能讓絕對零度變成 -273.15000000000003，這裡夾回下限
    celsius = max(celsius, ABSOLUTE_ZERO["C"])

    if to_unit == "F":
        result = celsius_to_fahrenheit(celsius)
    elif to_unit == "K":
        result = celsius_to_kelvin(celsius)
    else:
        result = celsius
    return round(result, 2)


def print_demo():
    """沒有命令列參數時，印出示範轉換表。"""
    print("=== 攝氏 → 華氏 ===")
    for c in SAMPLES_C:
        print(f"{c:>8.2f} °C = {convert(c, 'C', 'F'):>8.2f} °F")

    print("=== 華氏 → 攝氏 ===")
    for f in SAMPLES_F:
        print(f"{f:>8.2f} °F = {convert(f, 'F', 'C'):>8.2f} °C")

    print("=== 攝氏 → 克氏 ===")
    for c in SAMPLES_C:
        print(f"{c:>8.2f} °C = {convert(c, 'C', 'K'):>8.2f} K")


def main(argv=None):
    parser = argparse.ArgumentParser(description="溫度單位轉換器（C / F / K）")
    parser.add_argument("value", type=float, nargs="?", help="要轉換的溫度")
    parser.add_argument("from_unit", nargs="?", default="C", help="原始單位（預設 C）")
    parser.add_argument("to_unit", nargs="?", default="F", help="目標單位（預設 F）")
    args = parser.parse_args(argv)

    if args.value is None:
        print_demo()
        return 0

    try:
        result = convert(args.value, args.from_unit, args.to_unit)
    except ValueError as error:
        print(f"輸入錯誤：{error}")
        return 1

    src = UNIT_SYMBOLS[normalize_unit(args.from_unit)]
    dst = UNIT_SYMBOLS[normalize_unit(args.to_unit)]
    print(f"{args.value} {src} = {result} {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
