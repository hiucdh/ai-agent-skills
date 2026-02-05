# Giới Thiệu về Agentic Skills

## Agentic Skills là gì?

**Agentic Skills** (Kỹ năng Tác nhân) là một khái niệm mạnh mẽ trong Google Antigravity IDE, cho phép bạn đóng gói kiến thức chuyên môn, quy trình làm việc (workflows), và công cụ thành các đơn vị module mà AI agent có thể sử dụng.

## Tại sao cần Agentic Skills?

### Vấn đề truyền thống
- Khi làm việc với AI, bạn thường phải giải thích lại cùng một quy trình nhiều lần
- Các best practices và quy ước dễ bị quên hoặc áp dụng không nhất quán
- Khó chia sẻ kiến thức chuyên môn giữa các thành viên trong team

### Giải pháp với Skills
- **Tái sử dụng**: Viết một lần, sử dụng mãi mãi
- **Nhất quán**: Đảm bảo AI luôn tuân theo đúng quy trình
- **Chia sẻ**: Dễ dàng chia sẻ kiến thức với team hoặc cộng đồng
- **Mở rộng**: Tăng khả năng của AI agent với các tác vụ chuyên biệt

## Khái niệm "Agentic Command Line"

Agentic Skills thể hiện khái niệm **"Agentic Command Line"** - một cách tiếp cận mới trong việc tương tác với AI:

- **Truyền thống**: Bạn ra lệnh cụ thể từng bước cho AI
- **Agentic**: Bạn cung cấp "kỹ năng" và AI tự động áp dụng khi phù hợp

Giống như việc bạn cài đặt các command-line tools (như `git`, `npm`, `docker`), nhưng thay vì bạn gọi chúng, AI agent sẽ tự động nhận biết khi nào cần sử dụng skill nào.

## Cấu trúc cơ bản của một Skill

Mỗi skill là một thư mục chứa:

```
skill-name/
├── SKILL.md              # File bắt buộc: Hướng dẫn chính
├── scripts/              # (Tùy chọn) Scripts hỗ trợ
├── examples/             # (Tùy chọn) Ví dụ tham khảo
└── resources/            # (Tùy chọn) Tài nguyên bổ sung
```

### File SKILL.md

Đây là file **BẮT BUỘC** và quan trọng nhất, bao gồm:

1. **YAML Frontmatter**: Metadata về skill
   ```yaml
   ---
   name: skill-name
   description: Mô tả ngắn gọn về skill
   ---
   ```

2. **Nội dung Markdown**: Hướng dẫn chi tiết
   - Khi nào sử dụng skill
   - Các bước thực hiện
   - Ví dụ minh họa
   - Lưu ý đặc biệt

## Cách hoạt động

1. **Kích hoạt**: Khi user yêu cầu một tác vụ, AI agent sẽ quét qua các skills có sẵn
2. **Nhận diện**: Dựa vào `description` trong frontmatter, AI xác định skill phù hợp
3. **Đọc hướng dẫn**: AI sử dụng tool `view_file` để đọc `SKILL.md`
4. **Thực thi**: AI tuân theo chính xác các hướng dẫn trong skill
5. **Hoàn thành**: Tác vụ được thực hiện đúng quy trình đã định nghĩa

## 5 Cấp độ của Skills

Repository `antigravity-skills` giới thiệu 5 cấp độ phức tạp:

### Level 1: Basic Routing (Định tuyến cơ bản)
- **Khái niệm**: Pure Prompt Engineering
- **Ví dụ**: `git-commit-formatter`
- **Chức năng**: Chỉ chứa hướng dẫn text thuần túy

### Level 2: Asset Utilization (Sử dụng tài nguyên)
- **Khái niệm**: Tải và sử dụng tài nguyên tĩnh
- **Ví dụ**: `license-header-adder`
- **Chức năng**: Đọc template từ thư mục `resources/`

### Level 3: Few-Shot Learning (Học từ ví dụ)
- **Khái niệm**: Học bằng cách tham khảo ví dụ
- **Ví dụ**: `json-to-pydantic`
- **Chức năng**: Sử dụng "Golden Example" thay vì hướng dẫn phức tạp

### Level 4: Tool Use & Validation (Sử dụng công cụ)
- **Khái niệm**: Ủy thác cho scripts xác định
- **Ví dụ**: `database-schema-validator`
- **Chức năng**: Chạy Python script để đảm bảo độ chính xác 100%

### Level 5: Composition (Kết hợp toàn diện)
- **Khái niệm**: Kết hợp scripts, templates, và examples
- **Ví dụ**: `adk-tool-scaffold`
- **Chức năng**: Điều phối toàn bộ workflow phức tạp

## Cài đặt và Sử dụng

### Cài đặt Local (Workspace)
```bash
# Copy skill vào thư mục .agent/skills/ của workspace
cp -r antigravity-skills/skills_tutorial/skill-name .agent/skills/
```

### Cài đặt Global (Toàn hệ thống)
```bash
# Copy skill vào thư mục global
cp -r antigravity-skills/skills_tutorial/skill-name ~/.gemini/antigravity/skills/
```

### Khởi động lại Agent
Sau khi cài đặt skill mới, bạn cần khởi động lại agent session để skills được tải.

## Lợi ích chính

1. **Tự động hóa**: AI tự động áp dụng best practices
2. **Chuẩn hóa**: Đảm bảo code quality và consistency
3. **Hiệu quả**: Giảm thời gian giải thích và lặp lại
4. **Mở rộng**: Dễ dàng thêm khả năng mới cho AI
5. **Chia sẻ**: Xây dựng thư viện skills cho team/community

## Kết luận

Agentic Skills biến AI agent từ một công cụ thụ động thành một đồng nghiệp chủ động, có khả năng tự áp dụng các best practices và quy trình làm việc chuẩn mực mà không cần bạn phải nhắc nhở mỗi lần.

---

**Tài liệu tham khảo:**
- Blog post: https://medium.com/google-cloud/tutorial-getting-started-with-antigravity-skills-864041811e0d
- Codelab: https://codelabs.developers.google.com/getting-started-with-antigravity-skills
- Community Hub: https://github.com/rominirani/google-antigravity-community-hub
