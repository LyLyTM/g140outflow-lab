# g140outflow-lab

Kiểm toán số học chính xác (phân số `Fraction`) đối với abstract của
Yuan Li, Gwenael Giacinti, Yang Su, Xinyu Li, Di Li,
*Outflow-Driven Cosmic-Ray Transport in the Massive-Star-Forming
Complex G140*, [arXiv:2612.46832](https://arxiv.org/abs/2612.46832)
(nộp 29/12/2026). Chỉ đọc abstract chính thức; lab này không chạy
mô hình vận chuyển gốc. Thư viện chuẩn thuần, không phụ thuộc ngoài.

## Abstract nói gì

- 17 năm dữ liệu Fermi-LAT (GeV) + khảo sát khí phân tử/nguyên tử
  hướng vùng G140; phát xạ gamma được mô tả tốt nhất bởi hai thành
  phần mở rộng SrcA và SrcB trong phân bố H₂/H I phức tạp.
- Phân tích vị trí–vận tốc: thành phần H I gần như nhất quán vận tốc
  ở −15 đến −10 km/s dọc hướng nối SrcB–SrcA, gợi ý một kênh khí.
- Hai kịch bản vận chuyển từ một quần thể cosmic-ray (CR) chung:
  khuếch tán đẳng hướng thuần không tái tạo đồng thời phổ của cả hai
  thành phần; thêm advection từ SrcB về SrcA cải thiện đáng kể
  joint fit. Mô hình khớp nhất: vận tốc advection 20 km/s, hơn 90%
  tổng năng lượng CR tiêm vào được gán cho thành phần vận chuyển
  về phía SrcA.

Abstract không in: Δχ²/Δlog-likelihood/AIC của phép so sánh hai kịch
bản, số bậc tự do, hệ số khuếch tán, khoảng cách/kích thước/độ ý
nghĩa của SrcA/SrcB, khoảng cách tới G140, khối lượng khí, chỉ số
phổ, năng lượng CR tuyệt đối, khoảng tin cậy của 20 km/s hay của
tỉ lệ >90%, dải năng lượng GeV cụ thể.

## Phát hiện của lab

1. **">90%" là cận dưới của một phân bổ gần như một phía**: phía
   SrcB còn <10%, tỉ số năng lượng >9:1, bất đối xứng
   (A−B)/(A+B) >80%. Nhưng cận dưới không phải giá trị: 95% cho tỉ
   số 19:1, 99% cho 99:1 — abstract không phân biệt được "chủ yếu
   một phía" với "gần như toàn bộ một phía", và tổng năng lượng
   tuyệt đối không được in nên >90% là của một lượng chưa biết.
2. **"Cải thiện đáng kể" không kèm thống kê kiểm định nào**: kịch
   bản advection thêm ít nhất vận tốc (và phân bổ năng lượng) làm
   tham số. Với mô hình lồng nhau, +2 tham số cần Δχ² > 5,99 (95%)
   hay > 9,21 (99%) mới có ý nghĩa — abstract không in Δχ², số bin
   phổ hay bậc tự do, nên người đọc không kiểm chứng được mức
   "đáng kể", và chỉ hai kịch bản được so (không có khuếch tán bất
   đẳng hướng, không có hai quần thể CR độc lập làm đối chứng
   trong abstract).
3. **20 km/s chậm theo thang thiên hà và thiếu khoảng cách để
   định cỡ**: 20 km/s = 20,45 pc/Myr, tức ~48.890 năm/pc — 10 pc
   mất 0,49 Myr, 100 pc mất 4,89 Myr, 500 pc mất 24,4 Myr. Abstract
   không in khoảng cách SrcA–SrcB hay khoảng cách tới G140, nên
   thời gian vận chuyển hàm ý (và việc nó có kịp tuổi vùng tạo sao
   hay không) không suy ra được từ abstract.
4. **Advection thắng khuếch tán hay không phụ thuộc hệ số khuếch
   tán không được in**: số Péclet Pe = vL/D. Minh họa: với D =
   10²⁸ cm²/s (thang khuếch tán CR thiên hà điển hình), Pe ở
   L = 100 pc chỉ 0,062 — khuếch tán trội; Pe = 1 ở 100 pc cần
   D ≤ 6,17×10²⁶ cm²/s, tức ức chế ~16×. Abstract không in D của
   mô hình khớp nhất, nên không biết kết luận advection đứng ở chế
   độ ức chế khuếch tán mạnh đến đâu.
5. **Kênh H I và advection khác trục đo**: kênh −15..−10 km/s rộng
   5 km/s, trung điểm −12,5 km/s; 20 km/s gấp 4× bề rộng kênh và
   1,6× |trung điểm|, nhưng vận tốc H I là vận tốc xuyên tâm (dọc
   tia nhìn) còn advection SrcB→SrcA là hướng trên mặt phẳng trời
   — hai con số không so trực tiếp được, và abstract không định
   lượng xác suất kênh khí thẳng hàng ngẫu nhiên (look-elsewhere
   khi chọn thành phần vận tốc "dọc hướng nối").
6. **17 năm là lợi thế biên nhỏ dần**: độ ý nghĩa thống kê tăng
   theo căn bậc hai thời gian phơi sáng — 17 năm chỉ hơn 15 năm
   1,065× và hơn 10 năm 1,304×, nếu sai số hệ thống (mô hình khí,
   nền khuếch tán) không trội. Abstract không in số đếm photon, độ
   ý nghĩa từng thành phần hay sai số hệ thống, nên không biết
   giới hạn hiện tại là thống kê hay hệ thống.

## Chạy

```bash
python3 -m unittest -v   # 16 test
python3 benchmark.py     # 6 bảng kiểm toán
```

## English summary

Exact-arithmetic audit of the abstract of Li et al.,
arXiv:2612.46832 (outflow-driven cosmic-ray transport in G140).
Findings: ">90% of injected CR energy toward SrcA" is a lower bound
on a near-one-sided split (SrcB <10%, ratio >9:1, asymmetry >80%;
95% would mean 19:1, 99% would mean 99:1) of an unprinted total;
"substantially improves the joint fit" comes with no Δχ², dof or
information criterion, while +2 nested parameters need Δχ²>5.99
(95%) — and only two scenarios are compared; 20 km/s is
20.45 pc/Myr (~48,890 yr/pc), but no SrcA–SrcB separation or
distance is printed, so the implied transport time cannot be sized;
whether advection beats diffusion hinges on the unprinted diffusion
coefficient (Péclet vL/D = 0.062 at 100 pc for D=1e28 cm²/s; Pe=1
needs D≤6.17e26, ~16× suppression); the H I channel (−15..−10 km/s,
width 5) is a radial velocity while advection is sky-plane, so the
numbers are not directly comparable and chance alignment is not
quantified; 17 years of Fermi-LAT beats 15 years by only 1.065× in
significance (sqrt exposure), with no counts or systematics printed.
Standard library only; 16 tests.
