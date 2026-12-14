# Đặc tả thuật toán

## Search
- A* baseline: tìm đường trên graph theo chi phí đường đi, không mô hình hóa pin/sạc.
- Dijkstra mở rộng: tìm đường trên không gian trạng thái có MOVE/CHARGE, chi phí thời gian không âm.
- A* mở rộng: trạng thái gồm (node, energy); cạnh MOVE trừ năng lượng và cộng thời gian đi; hành động CHARGE tăng năng lượng và cộng thời gian sạc.
- Greedy Best-First: thuật toán đối chứng theo heuristic; không mặc định đảm bảo tối ưu.

## Heuristic
Có thể dùng thời gian đường chim bay chia cho tốc độ tối đa hợp lệ. Không tính thời gian sạc trong heuristic nếu muốn một cận dưới đơn giản. Phải kiểm chứng heuristic không vượt quá chi phí tối ưu còn lại.

## Energy feasibility
Chỉ sinh successor MOVE khi năng lượng hiện tại đủ cho năng lượng tiêu hao dự kiến cộng dự phòng an toàn. Trạm sạc chỉ tạo successor CHARGE khi đang ở trạm hoạt động và pin chưa đạt giới hạn.

## Dominance
Tại cùng node, trạng thái A trội trạng thái B nếu A có năng lượng >= B và chi phí đã đi <= B (với cùng giả định mô hình). Có thể loại B nếu điều kiện dominance được chứng minh phù hợp với mô hình sạc/chi phí.

## Thực nghiệm
So sánh trên cùng map, start, goal, station set và tham số. Báo cáo feasibility, journey time, drive time, charging time, distance, số lần sạc, expanded states và runtime. Chạy ít nhất ba mức năng lượng.
