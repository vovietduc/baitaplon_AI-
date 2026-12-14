# Kiến trúc hệ thống

## Mục tiêu
Xây dựng bộ lập lộ trình xe điện trên đồ thị, tối ưu tổng thời gian hành trình trong khi thỏa mãn giới hạn năng lượng và khả năng tiếp cận trạm sạc.

## Luồng xử lý
1. Environment cung cấp graph, vehicle, charging stations và trạng thái ban đầu.
2. ML (khi được bật) ước lượng năng lượng tiêu hao cho cạnh; baseline vật lý/mô phỏng vẫn phải tồn tại.
3. Logic kiểm tra các điều kiện an toàn và trạng thái trạm sạc.
4. EV Agent tiếp nhận percept, chọn mục tiêu và gọi planner.
5. Search tìm chuỗi hành động MOVE/CHARGE.
6. UI trình bày tuyến đường, các lần sạc, chi phí và log giải thích.

## Trách nhiệm module
- `environment`: dữ liệu bản đồ, cạnh đường, xe và trạm sạc.
- `search`: thuật toán tìm kiếm độc lập với giao diện.
- `logic`: facts, rules và forward chaining.
- `agents`: vòng lặp perceive–decide–act.
- `ml`: sinh dữ liệu, huấn luyện, dự đoán và đánh giá.
- `planner`: điều phối Search, Logic và mô hình tiêu hao.
- `evaluation`: benchmark và metrics.
- `app`: giao diện Streamlit.

## Nguyên tắc mô hình
- Trạng thái tìm kiếm tối thiểu gồm vị trí và năng lượng còn lại; cần phân biệt hai trạng thái ở cùng nút nhưng khác năng lượng.
- Có hai hành động: MOVE và CHARGE.
- Chi phí mục tiêu là tổng thời gian di chuyển + thời gian sạc.
- A* chỉ được tuyên bố tối ưu khi heuristic admissible và các điều kiện của thuật toán được đáp ứng.
- ML dự đoán từ dữ liệu tổng hợp chỉ chứng minh khả năng trên môi trường mô phỏng, không đại diện độ chính xác ngoài đời.

## Hợp đồng tích hợp
Các module không được import ngược từ `app/`. UI chỉ gọi lớp planner/agent công khai. Cấu trúc dữ liệu chung được định nghĩa trong `environment/` và ghi rõ trong docstring.
