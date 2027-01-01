[![Tư duy thuật toán trong kỷ nguyên AI tạo sinh của Kim Phuc Tran. Hãy chọn một trạm kiểm thử cho con chip.](docs/interface.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi)

<p align="center">
  <strong><a href="https://kimphuctran.github.io/algorithmic-thinking/?lang=vi">Mở phòng thực hành</a></strong> &nbsp; · &nbsp;
  <a href="https://kimphuctran.github.io/algorithmic-thinking/?lang=vi#chip-testing">Lập lịch kiểm thử chip</a> &nbsp; · &nbsp;
  <a href="https://kimphuctran.github.io/algorithmic-thinking/?lang=vi#notebooks">26 notebook</a> &nbsp; · &nbsp;
  <a href="https://colab.research.google.com/github/kimphuctran/algorithmic-thinking/blob/master/labs/First_Steps.ipynb">Bắt đầu trong Colab</a> &nbsp; · &nbsp;
  <a href="https://github.com/kimphuctran/algorithmic-thinking/archive/refs/heads/master.zip">Tải tệp ZIP</a>
</p>

# Tư duy thuật toán trong kỷ nguyên AI tạo sinh

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

[Sinh viên năm nhất ENSAIT · Algorithmique (giảng dạy bằng tiếng Pháp)](https://kimphuctran.github.io/algorithmic-thinking/ensait/) · Học phần thuật toán 15 giờ cho sinh viên kỹ sư dệt. Sinh viên học logic trên giấy, thiết kế bằng giả mã rồi thực hành bằng Python qua một bài giảng lý thuyết liền mạch 4 giờ, một buổi bài tập 2 giờ và ba buổi thực hành (mỗi buổi 3 giờ) về thiết kế vật liệu dệt, thiết bị đeo và chuỗi cung ứng.

[Học kỳ quốc tế ENSAIT · Đổi mới sáng tạo trong dệt may và thời trang (INNO01)](https://kimphuctran.github.io/algorithmic-thinking/inno01/) · Tám giờ bài giảng minh họa bằng tiếng Anh và bốn bài thực hành trên trình duyệt về thiết kế trang phục, dệt may thông minh, kiểm tra ngoại quan và dự báo nhu cầu.

*Từ bài toán thực tế đến giải pháp tính toán có trách nhiệm*  
[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · ENSAIT, Université de Lille · Tài liệu thực hành cho sinh viên

Sáu chip đến phòng kiểm thử cùng lúc. Ba trạm lần lượt có bốn, hai và hai mẫu đang đợi. Phần mềm chuyển mỗi chip đến trạm đầu tiên trong số các trạm có hàng đợi ngắn nhất. **Điều gì xảy ra nếu cả sáu lần phân công đều dựa vào cùng một ảnh chụp trạng thái hàng đợi?**

[Chọn một trạm](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi&lab=queue#experiments), sau đó chuyển sang cập nhật hàng đợi sau mỗi lần phân công. Thí nghiệm đưa bài toán căng tin ở chương 1 và 12 vào nhà máy bán dẫn. Vòng lặp giữ nguyên, còn thông tin cho quyết định kế tiếp thay đổi.

## Hàng ngắn nhất có thể thành hàng dài nhất không?

Sáu chip vừa đến để kiểm thử. Ba trạm đang có lần lượt 4, 2 và 2 chip chờ. Bạn sẽ chuyển chip đầu tiên đến trạm nào?

[![Tổng thời gian chờ của sáu chip là 27 phút nếu dùng số liệu ban đầu và 18 phút nếu cập nhật sau mỗi lần phân công.](teaching-figures/queue-refresh.vi.svg)](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=vi#queue-refresh)

Thử cả hai cách phân công rồi cộng thời gian chờ của sáu chip. Cập nhật độ dài từng hàng sau mỗi lần phân công giúp tiết kiệm bao nhiêu phút?

[Xem hình](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=vi#queue-refresh) · [Thử làm bài](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi&lab=queue#experiments)

## Hai nhà máy, một máy kiểm thử chip

Nhà máy cảm biến ô tô và nhà máy màn hình máy bay đều cần dùng cùng một máy kiểm thử trước khi bàn giao ca. Một lô còn thiếu hồ sơ. Có thể một phút nữa sẽ có thêm yêu cầu. Bạn có để máy chờ không?

[![Năm lô, hai chương trình kiểm thử, còn mười hai phút trước khi bàn giao ca. Hãy chọn các lô cần kiểm thử.](docs/chip-testing.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi#chip-testing)

[Thử lập lịch](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi#chip-testing) · [Đọc đề bài dự án](guide/semester.md#chip-testing-capstone) · [So sánh hai thuật toán bằng Python](code/chip_test.py)

Hồ sơ sản xuất và thời gian đều giả lập. Điểm ưu tiên giúp chọn lô để kiểm thử trước khi bàn giao ca. Trong bài này, việc cho phép xuất lô đã kiểm thử cần qua một bước xét duyệt chất lượng riêng.

Theo dõi hai dây chuyền qua [chỉ mục tìm kiếm để xác minh chip](labs/GenAI_1_Tokens.ipynb), [kiểm tra quang học và đào tạo](labs/Transfer_2.ipynb) và [bài tập TRACE về truy xuất nguồn gốc mẫu](guide/trace.md).

## Bốn thí nghiệm trên trình duyệt

| Thí nghiệm | Dự đoán kết quả | Làm tiếp bằng Python |
| --- | --- | --- |
| [Hàng đợi](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi&lab=queue#experiments) · Ch. 1 và 12 | Chip nào đợi lâu nhất nếu mọi lần phân công đều dùng cùng số mẫu ban đầu? | [Bước đầu với Python](labs/First_Steps.ipynb) |
| [Xếp ba lô](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi&lab=packing#experiments) · Ch. 4 | Có nên chọn trước vật phẩm đạt nhiều điểm nhất trên mỗi kilôgam? | [Ba lô và quy hoạch động](labs/Design_3_Packing.ipynb) |
| [Truy xuất](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi&lab=retrieval#experiments) · Ch. 9 | Hai đoạn văn nào cung cấp nhiều dữ kiện khác nhau nhất cho mô hình? | [Tìm kiếm và độ bao phủ](labs/Design_5_Retrieval.ipynb) |
| [Giải mã](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi&lab=decoding#experiments) · Ch. 6 và 9 | Chọn token đầu có xác suất cao nhất có thể khiến ta bỏ qua cặp có xác suất cao nhất không? | [Tìm kiếm theo chùm và trên cây](labs/Design_6_Decoding.ipynb) |

<details>
<summary>Xem trước thí nghiệm ba lô và giải mã</summary>

| [Xếp bốn dụng cụ](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi&lab=packing#experiments) | [Theo dõi chuỗi token](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi&lab=decoding#experiments) |
| --- | --- |
| [![Ba lô giới hạn bảy kilôgam](docs/packing.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi&lab=packing#experiments) | [![Cây giải mã với chùm rộng hai](docs/decoding.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi&lab=decoding#experiments) |

</details>

## Tìm theo chương

[Hướng dẫn đọc](guide/README.md) liên kết **12 chương** với **10 bài thực hành đánh số, 6 notebook thiết kế và 10 chuyên đề**. Mỗi notebook chạy độc lập. Trong [thư viện notebook](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi#notebooks), bạn có thể lọc theo chương, mở bản sao trên Colab hoặc đọc mã nguồn trên GitHub.

| Phần | Nội dung khảo sát | Bắt đầu từ đây |
| --- | --- | --- |
| I · Ch. 2–3 | Xác định thông tin trạng thái cần lưu. Thử quy tắc, xóa khóa và khôi phục cấu trúc heap. | [Tuyến đường](labs/Design_1_Routes.ipynb) · [Cấu trúc](labs/Design_2_Structures.ipynb) |
| II · Ch. 4–5 | Đổi mục tiêu, khôi phục phương án tối ưu và đếm số phép tính tiết kiệm được. | [Lập lịch](labs/Scheduling.ipynb) · [Mở rộng quy mô](labs/Design_4_Scale.ipynb) |
| III · Ch. 6–8 | Xác định thời điểm có nhãn, theo dõi trọng số chú ý và đo số cảnh báo nhóm có thể rà soát. | [Token](labs/GenAI_1_Tokens.ipynb) · [Đánh giá](labs/Lab_06.ipynb) · [Phương án thay đổi](labs/Lab_07.ipynb) |
| IV · Ch. 9–11 | Tìm kiếm trong giới hạn ngân sách, tái hiện một quyết định và xác định khi nào cần tạm dừng dịch vụ. | [Tác nhân thị giác](labs/Vision_Agent.ipynb) · [Chuyên đề Gemini](labs/Gemini_Colab.ipynb) · [Luồng dữ liệu](labs/Streams.ipynb) |

<details>
<summary>Xem trước thư viện có chức năng tìm kiếm</summary>

[![Bộ lọc chương, dấu hoàn thành và liên kết Colab, GitHub](docs/library.png)](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi#notebooks)

</details>

## Kiểm tra một đề xuất

Đơn hàng thứ nhất có một sản phẩm được kiểm tra và sản phẩm đó bị hỏng. Đơn hàng thứ hai có chín sản phẩm được kiểm tra, tất cả đều nguyên vẹn. Hai chuyên viên báo cáo tỷ lệ hỏng lần lượt là 50% và 10%. Mỗi người đã trả lời câu hỏi nào?

Mở [11 tình huống kiểm toán](https://kimphuctran.github.io/algorithmic-thinking/?lang=vi#audit). Viết dự đoán trước khi xem đề xuất. Mỗi đề xuất có một lỗi được cài sẵn. Dùng **TRACE** để ghi cách phát hiện lỗi và xác định nhận định còn thiếu bằng chứng. [Ví dụ có lời giải](guide/trace.md) · [Dữ liệu tình huống](labs/replay_cards.json)

Tải ghi chú dưới dạng Markdown trước khi rời trang. Ghi chú chỉ nằm trong thẻ hiện tại. Trình duyệt lưu riêng dấu hoàn thành notebook nếu có thể dùng bộ nhớ cục bộ.

## Tổ chức học kỳ

[Hai lộ trình 14 tuần](guide/semester.md) bao quát thiết kế thuật toán và ứng dụng kỹ thuật. Trong [đồ án kiểm thử chip](guide/semester.md#chip-testing-capstone), một nhóm bảo vệ thuật toán của mình, nhóm kia kiểm tra đề xuất khi hồ sơ đến muộn hoặc còn thiếu. Hai nhóm đổi vai khi tổng kết ca.

## Chạy trên máy cá nhân

[Tải xuống và giải nén](https://github.com/kimphuctran/algorithmic-thinking/archive/refs/heads/master.zip). Mở `docs/index.html` trong trình duyệt. Bốn thí nghiệm, công cụ lập lịch và các tình huống kiểm toán chạy ngoại tuyến, không cần máy chủ. Các liên kết Colab và GitHub cần Internet.

Dùng Python 3.10 trở lên và chạy các lệnh sau từ thư mục gốc của kho mã.

```bash
python3 code/first_queue.py
python3 code/chip_test.py --at 6 --pick A E
python3 code/chip_test.py --at 7 --compare
python3 code/design/packing.py
python3 code/design/decoding.py
python3 tools/check.py
```

Lệnh cuối kiểm tra mã Python, chạy các bộ kiểm thử, thực thi từng notebook bằng trình thông dịch riêng và so sánh ví dụ hàng đợi với phiên bản [C99](code/queue.c) nếu có trình biên dịch. Không cần gói bên ngoài. Dùng Jupyter để chỉnh sửa các ô trên máy cá nhân. Trong Colab, lưu bản sao trước khi sửa.

Các ví dụ đều dùng dữ liệu mô phỏng. Bài tập AI tạo sinh dùng ví dụ cố định và bảng xác suất nhỏ. Trò chuyện với AI là tùy chọn. Không cần tải mô hình, dùng GPU hay khóa API. Xem thêm lệnh trong [ghi chú gốc dành cho sinh viên](README_STUDENT.txt).

## Trích dẫn và quyền sử dụng

Tran, K. P. (2026). *Algorithmic Thinking in the Age of Generative AI: From Real-World Problems to Responsible Computational Solutions*. Bản thảo giảng dạy chỉnh sửa tháng 12 năm 2026.

[Trích dẫn tài liệu](CITATION.cff) · [Báo lỗi](https://github.com/kimphuctran/algorithmic-thinking/issues/new/choose) · [Trang của tác giả](https://sites.google.com/view/kim-phuc-tran)

© 2026 Kim Phuc Tran. Phiên bản này không quy định giấy phép nguồn mở riêng. Vui lòng liên hệ tác giả nếu muốn tái sử dụng hoặc phân phối lại. Giáo trình và tài liệu giảng viên được cung cấp riêng.
