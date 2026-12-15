# Phân công nhóm – Smart EV Route Planner (6 thành viên)

Repository: https://github.com/vovietduc/baitaplon_AI-

## 1. Mục tiêu và nguyên tắc phân công

Dự án xây dựng hệ thống lập lộ trình cho xe điện có xét đến dung lượng pin, mức tiêu thụ năng lượng, trạm sạc và các điều kiện vận hành. Các nội dung AI cần thể hiện gồm Intelligent Agent, Search Algorithms, Logic & Inference và Machine Learning.

Mỗi thành viên sở hữu một phạm vi code chính. Không tự ý sửa module thuộc người khác nếu chưa thống nhất qua nhóm. Mọi thay đổi được push lên feature branch và mở Pull Request vào `develop`; không push trực tiếp vào `main` hoặc `develop`.

## 2. Phân công module, nhánh và đầu ra

| Thành viên | Vai trò | Nhánh làm việc | Phạm vi code chính | Sản phẩm bàn giao |
|---|---|---|---|---|
| Lý Gia Bảo | Team Leader – Environment & Integration | `feature/environment-integration` | `src/environment/`, `src/planner/`, `configs/` | Graph/map generator, Vehicle, ChargingStation, dữ liệu môi trường và API thống nhất; tích hợp module |
| Thành Khang | Search Algorithms Engineer | `feature/search-algorithms` | `src/search/astar.py`, `src/search/dijkstra.py`, `src/search/greedy.py` | Dijkstra, A* baseline, Greedy (nếu dùng), heuristic, đường đi và cost; unit tests và phân tích độ phức tạp |
| Hùng Mạnh | Intelligent Agent & Logic Engineer | `feature/agent-logic` | `src/agents/`, `src/logic/` | EV Agent, Knowledge Base, luật an toàn, Forward Chaining/inference trace; test tình huống pin thấp, trạm lỗi, đường bị chặn |
| Thành Đạt | Dashboard & QA Engineer | `feature/dashboard-testing` | `app/`, `tests/` (test UI/integration), hỗ trợ tài liệu hướng dẫn | Streamlit dashboard, bản đồ/tuyến đường, pin, thời gian và trạm sạc; test tích hợp, hướng dẫn demo |
| Việt Đức | AI/ML & Optimization Engineer | `feature/ml-energy-planning` | `src/search/astar_energy.py`, `src/ml/train.py`, `src/ml/predict.py`, `src/ml/evaluate.py`, `src/evaluation/` | Energy-aware A* trên state (node, energy), MOVE/CHARGE, Random Forest dự đoán năng lượng, MAE/RMSE, benchmark và phân tích |
| Nhi | Data & Experiment Engineer | `feature/data-pipeline` | `src/ml/data_generator.py`, data schema/audit, `configs/experiments.yaml`, dữ liệu trong `data/generated/` | Synthetic dataset có seed, data validation/audit, feature/target definition, train/validation/test split, experiment configs và metadata |

## 3. Task breakdown theo thành viên

### T1 – Lý Gia Bảo: Environment & Integration
- [ ] T1.1 Thiết kế graph schema: node, edge, distance, speed, road attributes.
- [ ] T1.2 Hoàn thiện map/graph generator và bảo đảm kết quả tái lập bằng seed.
- [ ] T1.3 Hoàn thiện Vehicle: battery capacity, initial energy, reserve, charging rate.
- [ ] T1.4 Hoàn thiện ChargingStation: vị trí, trạng thái hoạt động, charging rate.
- [ ] T1.5 Thống nhất API đầu vào/đầu ra cho Agent, Search, ML và UI.
- [ ] T1.6 Tích hợp các module vào planner và chạy integration tests.

**Acceptance criteria:** graph hợp lệ; dữ liệu xe/trạm sạc được kiểm tra; API có ví dụ sử dụng; không import ngược từ UI vào src.

### T2 – Thành Khang: Search Algorithms
- [ ] T2.1 Hoàn thiện Dijkstra baseline.
- [ ] T2.2 Hoàn thiện A* baseline và heuristic.
- [ ] T2.3 Cài đặt Greedy Best-First Search nếu nằm trong phạm vi so sánh.
- [ ] T2.4 Trả về path, total cost, expanded states và runtime.
- [ ] T2.5 Viết unit tests cho graph nhỏ, không có đường đi và nhiều đường đi.
- [ ] T2.6 Ghi rõ điều kiện heuristic admissible/consistent và giới hạn thuật toán.

**Acceptance criteria:** kết quả đúng trên graph kiểm thử; API thống nhất với planner; có số liệu baseline để so sánh với Energy A*.

### T3 – Hùng Mạnh: Agent & Logic
- [ ] T3.1 Xây dựng EV Agent và cấu trúc percept/state/action.
- [ ] T3.2 Xây dựng Knowledge Base lưu trạng thái xe, đường và trạm sạc.
- [ ] T3.3 Viết rule kiểm tra pin dự trữ, trạm sạc và điều kiện đường.
- [ ] T3.4 Cài đặt Forward Chaining hoặc cơ chế inference theo kiến trúc nhóm.
- [ ] T3.5 Tạo inference trace giải thích vì sao Agent chọn MOVE/CHARGE/replan.
- [ ] T3.6 Viết test cho các tình huống an toàn và ngoại lệ.

**Acceptance criteria:** Agent chọn hành động hợp lệ; luật suy luận có test; có log giải thích quyết định.

### T4 – Thành Đạt: Dashboard & QA
- [ ] T4.1 Xây dựng trang nhập điểm đi/đến và thông số pin.
- [ ] T4.2 Hiển thị graph/bản đồ, tuyến đường và các điểm sạc.
- [ ] T4.3 Hiển thị battery profile, charging stops, journey time và energy cost.
- [ ] T4.4 Tạo trang so sánh kết quả thuật toán và mô hình ML.
- [ ] T4.5 Viết integration/smoke tests cho luồng demo.
- [ ] T4.6 Viết hướng dẫn chạy ứng dụng và kịch bản demo.

**Acceptance criteria:** chạy được theo README; UI không chứa logic thuật toán lõi; có luồng demo end-to-end.

### T5 – Việt Đức: AI/ML & Energy Optimization
- [ ] T5.1 Chốt contract với Nhi về schema, feature columns và target energy consumption.
- [ ] T5.2 Xây dựng baseline dự đoán năng lượng để đối chiếu.
- [ ] T5.3 Huấn luyện Random Forest và lưu cấu hình/model artifact phù hợp.
- [ ] T5.4 Đánh giá MAE, RMSE trên test set độc lập; phân tích sai số.
- [ ] T5.5 Hoàn thiện Energy-aware A* với state (node, energy).
- [ ] T5.6 Sinh successor MOVE khi đủ năng lượng và giữ reserve constraint.
- [ ] T5.7 Sinh successor CHARGE tại trạm hợp lệ; tính charging time/cost.
- [ ] T5.8 Kiểm tra heuristic, state dominance và điều kiện tối ưu theo objective.
- [ ] T5.9 Benchmark với Dijkstra/A* baseline trên nhiều mức pin ban đầu.
- [ ] T5.10 Viết tests cho hết pin, không có trạm sạc, cần sạc giữa đường, nhiều phương án tuyến.

**Acceptance criteria:** có test chứng minh route khả thi; không vi phạm battery reserve; báo cáo metric ML và benchmark có seed/cấu hình; không tuyên bố dữ liệu synthetic đại diện cho xe thật.

### T6 – Nhi: Data & Experiment Pipeline
- [ ] T6.1 Định nghĩa schema dataset và data dictionary (feature, unit, target).
- [ ] T6.2 Sinh synthetic data theo seed cố định và ghi lại công thức tạo nhãn.
- [ ] T6.3 Kiểm tra missing values, duplicates, invalid ranges và leakage.
- [ ] T6.4 Tạo train/validation/test split có thể tái lập.
- [ ] T6.5 Lưu metadata: seed, số mẫu, phiên bản schema và cấu hình.
- [ ] T6.6 Tạo experiment config cho các kịch bản graph/xe/pin/trạm sạc.
- [ ] T6.7 Bàn giao data loader/schema ổn định cho Việt Đức và nhóm.
- [ ] T6.8 Tạo bảng tổng hợp dataset và kết quả chạy thực nghiệm.

**Acceptance criteria:** pipeline chạy lại được; không có leakage giữa train/test; đơn vị và ý nghĩa feature rõ ràng; dataset có nguồn gốc synthetic được ghi chú.

## 4. Quy tắc phối hợp và ranh giới code

- Bảo sở hữu schema môi trường và là người duyệt thay đổi API dùng chung.
- Khang sở hữu các thuật toán baseline; Việt Đức sở hữu Energy-aware A*. Hai bên thống nhất interface nhưng không cùng sửa một file.
- Nhi sở hữu data generation, validation và experiment input; Việt Đức sở hữu model training/inference/evaluation.
- Mạnh sở hữu Agent/Logic; Agent gọi planner qua API, không tự cài đặt thuật toán tìm kiếm.
- Đạt sở hữu UI và test luồng ứng dụng; UI gọi API từ `src/`, không đặt thuật toán lõi trong `app/`.
- Khi cần sửa file thuộc người khác, tạo issue hoặc trao đổi trước; chia nhỏ PR để review dễ dàng.

## 5. Git workflow

| Nhánh | Mục đích | Ai push |
|---|---|---|
| `main` | Bản ổn định để demo/nộp | Chỉ merge PR từ `develop` |
| `develop` | Tích hợp tính năng | Merge PR từ feature branches |
| `feature/environment-integration` | Environment/API | Bảo |
| `feature/search-algorithms` | Search baselines | Khang |
| `feature/agent-logic` | Agent/Logic | Mạnh |
| `feature/dashboard-testing` | UI/QA | Đạt |
| `feature/ml-energy-planning` | Energy A*/ML | Việt Đức |
| `feature/data-pipeline` | Data/Experiments | Nhi |

Quy trình:
1. Pull code mới nhất từ `develop`.
2. Làm việc trên feature branch được giao.
3. Commit nhỏ, có nội dung rõ ràng; push lên đúng feature branch.
4. Mở Pull Request: base = `develop`, compare = feature branch.
5. Chạy test, tự review diff, nhờ ít nhất một thành viên review.
6. Chỉ merge khi CI/test pass và conflict đã được xử lý.
7. Trưởng nhóm tạo PR `develop` → `main` khi phiên bản tích hợp ổn định.

Lệnh khởi đầu:
```bash
git clone https://github.com/vovietduc/baitaplon_AI-.git
cd baitaplon_AI-
git checkout develop
git pull origin develop
git checkout feature/<ten-nhanh-cua-ban>
git merge develop
```

Lệnh push:
```bash
git status
git add <file-hoac-thu-muc>
git commit -m "feat(<module>): <mo-ta-ngan>"
git push -u origin feature/<ten-nhanh-cua-ban>
```

Mở PR trên GitHub với base branch là `develop`. Không dùng `git push origin main` hoặc `git push origin develop`.

## 6. Quy ước Pull Request và commit

- Commit: `feat(search): add dijkstra baseline`, `fix(ml): handle missing feature values`, `test(agent): cover low battery case`, `docs(data): describe synthetic features`.
- PR title: `[Module] Verb + outcome`, ví dụ `[ML] Add Random Forest energy predictor`.
- PR description phải có: mục tiêu, file thay đổi, cách chạy, test đã chạy, ảnh/log nếu là UI hoặc experiment, rủi ro/API thay đổi.
- PR nhỏ, tập trung một task; không gom code không liên quan.
- Không commit `.venv/`, secrets, dữ liệu cá nhân, file model lớn hoặc output sinh tự động chưa được thống nhất.

## 7. Definition of Done

1. Code chạy trên Python version được thống nhất trong project.
2. Có type hints/docstring cho API công khai.
3. Có unit test phù hợp; integration test chạy được khi merge.
4. Có hướng dẫn chạy hoặc ví dụ sử dụng.
5. Không phá vỡ contract của module khác.
6. Kết quả thực nghiệm có seed, config và metric.
7. PR được review trước khi merge vào `develop`.
8. Các thay đổi đã tích hợp được kiểm tra trước khi đưa vào `main`.

## 8. Danh sách thành viên

| STT | Họ tên | MSSV | GitHub username | Vai trò |
|---:|---|---|---|---|
| 1 | Lý Gia Bảo | Chưa cung cấp | Chưa cung cấp | Team Leader – Environment & Integration |
| 2 | Thành Khang | Chưa cung cấp | Chưa cung cấp | Search Algorithms Engineer |
| 3 | Hùng Mạnh | Chưa cung cấp | Chưa cung cấp | Intelligent Agent & Logic Engineer |
| 4 | Thành Đạt | Chưa cung cấp | Chưa cung cấp | Dashboard & QA Engineer |
| 5 | Việt Đức | Chưa cung cấp | vovietduc | AI/ML & Optimization Engineer |
| 6 | Nhi | Chưa cung cấp | Chưa cung cấp | Data & Experiment Engineer |
