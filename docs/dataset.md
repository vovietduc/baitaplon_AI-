# Dữ liệu và sinh bản đồ

Đề xuất tự sinh graph và charging stations theo seed xác định từ MSSV/nhóm để tái lập thí nghiệm.

## Bảng dữ liệu
- nodes: node_id, x, y, node_type.
- edges: source, target, distance_km, speed_kmh, road_type, slope_pct.
- charging_stations: station_id, node_id, power_kw, available.
- vehicle: capacity_kwh, initial_energy_kwh, reserve_kwh, consumption parameters.

## Tái lập
Mọi generator phải nhận seed rõ ràng. Lưu seed, cấu hình và phiên bản generator trong kết quả thí nghiệm.

## ML
Dữ liệu tiêu hao tổng hợp phải ghi rõ công thức/giả định sinh nhãn. Chia train/test theo seed; tránh rò rỉ các bản ghi gần trùng lặp giữa hai tập. Báo cáo MAE, RMSE và so sánh với baseline.
