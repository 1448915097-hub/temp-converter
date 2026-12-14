"""溫度單位轉換器 v1：攝氏 → 華氏。"""

SAMPLES_C = [-40, 0, 25, 37, 100]


def celsius_to_fahrenheit(celsius):
    """攝氏轉華氏：F = C × 9/5 + 32"""
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    print("=== 攝氏 → 華氏 ===")
    for c in SAMPLES_C:
        print(f"{c:>8.2f} °C = {celsius_to_fahrenheit(c):>8.2f} °F")
