# Hướng dẫn chạy (sẽ cập nhật khi các module hoàn thành)

## Yêu cầu
Python 3.11 trở lên.

## Cài đặt
```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Chạy giao diện
```bash
streamlit run app/main.py
```

## Chạy kiểm thử
```bash
python -m pytest -q
```

Lưu ý: repository hiện là scaffold; các chức năng planner và demo sẽ được hoàn thiện trong các sprint tiếp theo.
