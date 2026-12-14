# 溫度單位轉換器（Temperature Converter）

以 Python 撰寫的小工具，用來練習 Git 與 GitHub 版本控制流程。

## 執行方式

```
python temp_converter.py              # 顯示示範轉換表
python temp_converter.py 100 C F      # 100 °C → °F
python temp_converter.py 300 K C      # 300 K → °C
python -m unittest -v                 # 執行自動化測試
```

## 功能

- 攝氏（°C）、華氏（°F）、克氏（K）任意互轉
- 輸入驗證：拒絕低於絕對零度、非數字或不支援的單位
- 命令列參數介面（argparse）
- 9 項 unittest 回歸測試
