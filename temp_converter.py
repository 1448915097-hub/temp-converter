"""溫度單位轉換器 v2：攝氏 ⇄ 華氏 雙向轉換。"""

SAMPLES_C = [-40, 0, 25, 37, 100]
SAMPLES_F = [-40, 32, 77, 98.6, 212]


def celsius_to_fahrenheit(celsius):
    """攝氏轉華氏：F = C × 9/5 + 32"""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """華氏轉攝氏：C = (F − 32) × 5/9"""
    return (fahrenheit - 32) * 5 / 9


if __name__ == "__main__":
    print("=== 攝氏 → 華氏 ===")
    for c in SAMPLES_C:
        print(f"{c:>8.2f} °C = {celsius_to_fahrenheit(c):>8.2f} °F")

    print("=== 華氏 → 攝氏 ===")
    for f in SAMPLES_F:
        print(f"{f:>8.2f} °F = {fahrenheit_to_celsius(f):>8.2f} °C")
