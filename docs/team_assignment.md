# Phân công nhóm – 5 thành viên

Repository: https://github.com/vovietduc/baitaplon_AI-

> Phân công đã điều chỉnh theo nguyện vọng: Việt Đức tập trung phát triển thuật toán và Machine Learning; báo cáo Word/slide là nhiệm vụ hỗ trợ, không phải phần việc chính.

## 1. Phân công theo module

| Thành viên | Vai trò | Module chính | Nhiệm vụ và sản phẩm bàn giao |
|---|---|---|---|
| Lý Gia Bảo | Trưởng nhóm – Environment & Integration | `src/environment/`, `src/planner/`, `configs/` | Thiết kế đồ thị giao thông, bản đồ, xe điện, trạm sạc; thống nhất API; tích hợp các module và quản lý tiến độ. |
| Thành Khang | Search Algorithms – Baselines | `src/search/astar.py`, `src/search/dijkstra.py`, `src/search/greedy.py` | Cài đặt/kiểm thử A* cơ bản, Dijkstra, Greedy; giải thích độ phức tạp, heuristic và lập bảng đối chứng. Phối hợp với Việt Đức để thống nhất giao diện Search. |
| Hùng Mạnh | Intelligent Agent & Logic | `src/agents/`, `src/logic/` | Xây dựng EV Agent, Knowledge Base, luật an toàn, Forward Chaining, inference trace; kiểm thử tình huống pin thấp/trạm sạc lỗi/đường đóng. |
| Thành Đạt | Dashboard, Data Support & QA | `app/`, `tests/`, hỗ trợ `data/` | Xây dựng Streamlit, trực quan hóa bản đồ/tuyến đường/pin/kết quả; hỗ trợ chuẩn bị dữ liệu và kiểm thử tích hợp; hướng dẫn sử dụng. |
| Việt Đức | AI Core Developer – Energy A* & Machine Learning | `src/search/astar_energy.py`, `src/ml/`, `src/evaluation/` | Phát triển A* mở rộng trạng thái (node, energy) với MOVE/CHARGE; xây dựng pipeline Random Forest dự đoán tiêu hao năng lượng; đánh giá MAE/RMSE; benchmark và phân tích kết quả. Hỗ trợ báo cáo Word, slide và phản biện. |

## 2. Quyền sở hữu và phối hợp

- Việt Đức là người phụ trách kỹ thuật chính cho A* có ràng buộc năng lượng và Machine Learning. Thành Khang phụ trách các thuật toán baseline độc lập để so sánh.
- Thành Đạt hỗ trợ dữ liệu/kiểm thử cho ML nhưng không thay Việt Đức quyết định thiết kế mô hình và phân tích thuật toán.
- Lý Gia Bảo thống nhất cấu trúc dữ liệu/API và chịu trách nhiệm tích hợp cuối.
- Hùng Mạnh cung cấp kết quả suy diễn và log Agent để UI hiển thị.
- Mọi thay đổi API phải được trao đổi trước khi merge.

## 3. Quy tắc làm việc

- Mỗi thành viên phải viết test cho module phụ trách và cung cấp giải thích kỹ thuật cho phần báo cáo.
- Mỗi Pull Request cần mô tả thay đổi, cách chạy và kết quả test.
- Không commit dữ liệu cá nhân, secrets, môi trường ảo hoặc model lớn.
- Báo cáo Word, slide và kịch bản demo là sản phẩm chung; Việt Đức chỉ hỗ trợ phần nội dung kỹ thuật của mình, không phải người làm tài liệu duy nhất.

## 4. Definition of Done

1. Code chạy được trên Python 3.11+.
2. Có test phù hợp và test pass.
3. Có docstring/type hints ở hàm công khai.
4. Không phá vỡ API đã thống nhất.
5. Có hướng dẫn chạy hoặc ví dụ sử dụng.
6. Pull Request được review trước khi merge vào `develop`.
7. Kết quả thực nghiệm có seed, cấu hình và số liệu tái lập được.

## 5. Thành viên

| STT | Họ tên | MSSV | GitHub username | Vai trò |
|---:|---|---|---|---|
| 1 | Lý Gia Bảo | Chưa cung cấp | Chưa cung cấp | Trưởng nhóm – Environment & Integration |
| 2 | Thành Khang | Chưa cung cấp | Chưa cung cấp | Search Algorithms – Baselines |
| 3 | Hùng Mạnh | Chưa cung cấp | Chưa cung cấp | Intelligent Agent & Logic |
| 4 | Thành Đạt | Chưa cung cấp | Chưa cung cấp | Dashboard, Data Support & QA |
| 5 | Việt Đức | Chưa cung cấp | Chưa cung cấp | AI Core Developer – Energy A* & ML |
