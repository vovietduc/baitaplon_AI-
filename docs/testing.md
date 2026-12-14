# Kế hoạch kiểm thử

- Unit test graph và map generator (seed tái lập).
- Unit test tính năng lượng tiêu hao và thời gian.
- Test A* và Dijkstra trên graph nhỏ có đáp án biết trước.
- Test ràng buộc pin: không cho phép MOVE nếu thiếu năng lượng.
- Test CHARGE: chỉ sạc tại trạm đang hoạt động, không vượt dung lượng pin.
- Test logic: facts kích hoạt đúng rule và inference trace.
- Test Agent: chọn planner và trả về hành động hợp lệ.
- Test ML: pipeline chạy được, metric hữu hạn, không dùng test set khi train.
- Integration test: start-to-goal, có trạm sạc, trạm hỏng, không có route khả thi.
