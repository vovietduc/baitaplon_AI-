# Phân công nhóm – 5 thành viên

Repository: https://github.com/vovietduc/baitaplon_AI-

> Danh sách thành viên đã được cập nhật theo thông tin nhóm cung cấp. MSSV và GitHub username sẽ bổ sung sau khi nhóm xác nhận.

| Vai trò | Module | Phạm vi công việc | Bàn giao |
|---|---|---|---|
| TV1 – Trưởng nhóm/System | `src/environment/`, `src/planner/`, `configs/` | Thiết kế đồ thị, sinh bản đồ theo seed/MSSV, mô hình xe/trạm sạc, tích hợp | Environment chạy được, planner tích hợp |
| TV2 – Search | `src/search/` | A* cơ bản, A* mở rộng trạng thái (node, energy), Dijkstra, Greedy, kiểm thử | Thuật toán, giải thích heuristic, bảng so sánh |
| TV3 – Agent & Logic | `src/agents/`, `src/logic/` | EV Agent, knowledge base, luật, forward chaining, log quyết định | Agent hoạt động, test luật |
| TV4 – Machine Learning | `src/ml/`, `data/`, `models/` | Sinh dữ liệu có seed, baseline, Random Forest, đánh giá MAE/RMSE | Pipeline train/evaluate, model tái tạo được |
| TV5 – UI, QA & Docs | `app/`, `tests/`, `docs/user_guide.md` | Streamlit, hiển thị bản đồ/kết quả, test tích hợp, hướng dẫn chạy | Demo, test report, hướng dẫn sử dụng |

## Quy tắc phối hợp
- Mỗi thành viên phải viết test cho module mình phụ trách.
- Mỗi thành viên nộp phần giải thích thuật toán và kết quả thực nghiệm cho báo cáo.
- TV1 chịu trách nhiệm tích hợp; TV5 tổng hợp tài liệu, không làm thay phần báo cáo kỹ thuật của các thành viên.
- Không commit dữ liệu cá nhân, secrets, môi trường ảo hoặc model lớn.

## Definition of Done
1. Code chạy được trên Python 3.11+.
2. Có test phù hợp và test pass.
3. Có docstring/type hints ở hàm công khai.
4. Không phá vỡ API đã thống nhất.
5. Có hướng dẫn chạy hoặc ví dụ sử dụng.
6. Pull Request được review trước khi merge vào `develop`.

## Thành viên
| STT | Họ tên | MSSV | GitHub username | Vai trò |
|---:|---|---|---|---|
| 1 | Lý Gia Bảo | Chưa cung cấp | Chưa cung cấp | TV1 – Trưởng nhóm/System |
| 2 | Thành Khang | Chưa cung cấp | Chưa cung cấp | TV2 – Search |
| 3 | Hùng Mạnh | Chưa cung cấp | Chưa cung cấp | TV3 – Agent & Logic |
| 4 | Thành Đạt | Chưa cung cấp | Chưa cung cấp | TV4 – Machine Learning |
| 5 | Việt Đức | Chưa cung cấp | Chưa cung cấp | TV5 – UI, QA & Docs |
