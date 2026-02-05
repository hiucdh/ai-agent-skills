# Tài Liệu Hướng Dẫn Agentic Skills

Tài liệu hướng dẫn hoàn chỉnh về **Agentic Skills** trong Google Antigravity IDE, được viết bằng tiếng Việt.

---

## 📚 Mục lục

### [01. Giới Thiệu về Agentic Skills](./01-gioi-thieu-agentic-skills.md)
- Agentic Skills là gì?
- Tại sao cần Agentic Skills?
- Khái niệm "Agentic Command Line"
- Cấu trúc cơ bản của một Skill
- Cách hoạt động
- 5 Cấp độ của Skills
- Cài đặt và Sử dụng

**Đọc file này trước tiên** để hiểu tổng quan về Agentic Skills.

---

### [02. Cấu Trúc Chi Tiết của một Skill](./02-cau-truc-skill.md)
- Cấu trúc thư mục chuẩn
- File SKILL.md (Bắt buộc)
  - YAML Frontmatter
  - Nội dung Markdown
- Thư mục scripts/ (Tùy chọn)
- Thư mục examples/ (Tùy chọn)
- Thư mục resources/ (Tùy chọn)
- Quy tắc đặt tên
- Checklist tạo Skill mới

**Đọc file này** khi bạn muốn hiểu chi tiết về cấu trúc và các thành phần của một Skill.

---

### [03. 5 Cấp Độ Phát Triển Skills](./03-5-cap-do-skills.md)

#### Level 1: Basic Routing (Định tuyến cơ bản)
- Khái niệm: Pure Prompt Engineering
- Skill mẫu: `git-commit-formatter`
- Khi nào sử dụng

#### Level 2: Asset Utilization (Sử dụng tài nguyên)
- Khái niệm: Loading Static Resources
- Skill mẫu: `license-header-adder`
- Workflow và ví dụ

#### Level 3: Few-Shot Learning (Học từ ví dụ)
- Khái niệm: Learning by Example
- Skill mẫu: `json-to-pydantic`
- Golden Examples

#### Level 4: Tool Use & Validation (Sử dụng công cụ)
- Khái niệm: Delegating to Deterministic Scripts
- Skill mẫu: `database-schema-validator`
- Validation scripts

#### Level 5: Composition (Kết hợp toàn diện)
- Khái niệm: Combining Scripts, Templates, and Examples
- Skill mẫu: `adk-tool-scaffold`
- Workflow phức tạp

**Đọc file này** để hiểu lộ trình phát triển Skills từ đơn giản đến phức tạp.

---

### [04. Hướng Dẫn Tạo Skill Đầu Tiên](./04-tao-skill-dau-tien.md)
- Bước 1: Xác định Tác vụ
- Bước 2: Tạo Cấu trúc Thư mục
- Bước 3: Viết YAML Frontmatter
- Bước 4: Viết Hướng dẫn Chi tiết
- Bước 5: Test Skill
- Bước 6: Cải tiến Skill (Tùy chọn)
- Bước 7: Chia sẻ Skill
- Checklist Hoàn chỉnh
- Tips và Best Practices

**Đọc file này** khi bạn sẵn sàng tạo Skill đầu tiên của mình.

---

### [05. Best Practices và Tips](./05-best-practices.md)
1. Viết Description Hiệu quả
2. Viết Instructions Rõ ràng
3. Chọn Level Phù hợp
4. Tổ chức Files và Folders
5. Testing và Debugging
6. Performance và Optimization
7. Documentation và Maintenance
8. Security Best Practices
9. Collaboration và Sharing
10. Common Pitfalls (Lỗi thường gặp)

**Đọc file này** để nắm vững các best practices và tránh các lỗi phổ biến.

---

### [06. Ví Dụ Thực Tế: Phân Tích Chi Tiết](./06-vi-du-thuc-te.md)
- Ví dụ 1: `git-commit-formatter` (Level 1)
- Ví dụ 2: `license-header-adder` (Level 2)
- Ví dụ 3: `json-to-pydantic` (Level 3)
- Ví dụ 4: `database-schema-validator` (Level 4)
- Ví dụ 5: `adk-tool-scaffold` (Level 5)
- So sánh 5 Levels
- Bài học rút ra

**Đọc file này** để xem phân tích chi tiết các Skills mẫu từ repository `antigravity-skills`.

---

### [07. High-Density Skills - Chuẩn Chuyên Nghiệp](./07-high-density-skills.md)
- Token Economy - Khái niệm cốt lõi
- Chuẩn High-Density
- ...
- So sánh với Antigravity Skills

**Đọc file này** để hiểu về chuẩn chuyên nghiệp từ `agent-skills-standard` repository.

---

### [09. Awesome Skills Collection - Thư viện Khổng lồ](./09-awesome-skills-collection.md)
- Giới thiệu bộ 630+ skills cho mọi AI Agents
- Các gói Bundle theo vai trò (Web, Security, AI...)
- Cách cài đặt và sử dụng trong Antigravity IDE
- So sánh vai trò với Standard Skills

**Đọc file này** để khám phá kho tàng skills có sẵn để sử dụng ngay.

---

## 🚀 Lộ trình học tập đề xuất

### Cho người mới bắt đầu:
1. ✅ Đọc [01. Giới Thiệu](./01-gioi-thieu-agentic-skills.md) - Hiểu khái niệm cơ bản
2. ✅ Đọc [02. Cấu Trúc](./02-cau-truc-skill.md) - Hiểu cấu trúc Skill
3. ✅ Đọc [03. 5 Cấp Độ](./03-5-cap-do-skills.md) - Level 1 và 2
4. ✅ Thực hành: Tạo một Skill Level 1 đơn giản
5. ✅ Đọc [04. Tạo Skill Đầu Tiên](./04-tao-skill-dau-tien.md) - Làm theo hướng dẫn
6. ✅ Đọc [05. Best Practices](./05-best-practices.md) - Phần 1-5

### Cho người có kinh nghiệm:
1. ✅ Skim qua [01. Giới Thiệu](./01-gioi-thieu-agentic-skills.md)
2. ✅ Đọc [03. 5 Cấp Độ](./03-5-cap-do-skills.md) - Tất cả levels
3. ✅ Đọc [06. Ví Dụ Thực Tế](./06-vi-du-thuc-te.md) - Phân tích chi tiết
4. ✅ Thực hành: Tạo Skill Level 3-5
5. ✅ Đọc [05. Best Practices](./05-best-practices.md) - Toàn bộ
6. ✅ Chia sẻ Skills với cộng đồng

### Cho Production/Team (Nâng cao):
1. ✅ Hoàn thành lộ trình "Có kinh nghiệm"
2. ✅ Đọc [07. High-Density Skills](./07-high-density-skills.md) - Chuẩn chuyên nghiệp
3. ✅ Học Token Economy và Progressive Disclosure
4. ✅ Thực hành: Compress existing skills
5. ✅ Setup CLI tool và private registry
6. ✅ Áp dụng vào production projects

---

## 📦 Repository gốc

Tài liệu này dựa trên repository:
- **GitHub**: https://github.com/rominirani/antigravity-skills
- **Blog post**: https://medium.com/google-cloud/tutorial-getting-started-with-antigravity-skills-864041811e0d
- **Codelab**: https://codelabs.developers.google.com/getting-started-with-antigravity-skills

---

## 🛠️ Cài đặt Skills từ Repository

### Cài đặt Local (Workspace)
```bash
# Clone repository
git clone https://github.com/rominirani/antigravity-skills.git

# Copy skill vào workspace
cp -r antigravity-skills/skills_tutorial/git-commit-formatter .agent/skills/

# Hoặc copy tất cả skills
cp -r antigravity-skills/skills_tutorial/* .agent/skills/
```

### Cài đặt Global (Toàn hệ thống)
```bash
# Copy vào thư mục global
mkdir -p ~/.gemini/antigravity/skills/
cp -r antigravity-skills/skills_tutorial/* ~/.gemini/antigravity/skills/
```

### Khởi động lại Agent
Sau khi cài đặt, khởi động lại Antigravity agent session để skills được tải.

---

## 💡 Ví dụ Skills có thể tạo

### Development
- ✨ `api-endpoint-generator`: Tạo REST API endpoints
- ✨ `test-case-generator`: Tạo unit tests tự động
- ✨ `error-handler-wrapper`: Thêm error handling vào functions
- ✨ `logging-injector`: Thêm logging statements

### Documentation
- 📝 `readme-generator`: Tạo README.md từ code
- 📝 `changelog-formatter`: Format CHANGELOG.md theo chuẩn
- 📝 `api-doc-generator`: Tạo API documentation
- 📝 `code-comment-adder`: Thêm comments vào code

### Code Quality
- 🔍 `code-reviewer`: Review code theo checklist
- 🔍 `security-scanner`: Scan security issues
- 🔍 `performance-optimizer`: Đề xuất optimizations
- 🔍 `dependency-updater`: Update dependencies an toàn

### DevOps
- 🚀 `dockerfile-generator`: Tạo Dockerfile tối ưu
- 🚀 `ci-pipeline-creator`: Tạo CI/CD config
- 🚀 `k8s-manifest-generator`: Tạo Kubernetes manifests
- 🚀 `terraform-module-scaffold`: Scaffold Terraform modules

---

## 🤝 Đóng góp

Nếu bạn muốn đóng góp vào tài liệu này:

1. Fork repository
2. Tạo branch mới: `git checkout -b feature/improvement`
3. Commit changes: `git commit -m "docs: improve explanation of Level 3"`
4. Push to branch: `git push origin feature/improvement`
5. Tạo Pull Request

---

## 📄 License

Tài liệu này được phát hành dưới giấy phép **MIT License**.

Repository gốc `antigravity-skills` sử dụng **Apache 2.0 License**.

---

## 📞 Liên hệ và Hỗ trợ

### Community Resources
- **Google Antigravity Community Hub**: https://github.com/rominirani/google-antigravity-community-hub
- **Official Documentation**: https://antigravity.google

### Câu hỏi thường gặp

**Q: Skill được lưu ở đâu?**
- Local: `<workspace>/.agent/skills/`
- Global: `~/.gemini/antigravity/skills/`

**Q: Làm sao biết AI đã load skill?**
- Yêu cầu AI thực hiện tác vụ liên quan
- Xem AI có đọc SKILL.md không (trong conversation history)

**Q: Skill không hoạt động?**
- Kiểm tra `description` có đủ rõ ràng không
- Thử yêu cầu AI một cách cụ thể hơn
- Xem phần [Debugging](./05-best-practices.md#testing-và-debugging)

**Q: Có thể chia sẻ skill với team không?**
- Có! Đẩy lên Git repository
- Team clone về và copy vào `.agent/skills/`
- Hoặc sử dụng Git submodules

**Q: Skill có thể gọi skill khác không?**
- Hiện tại chưa hỗ trợ trực tiếp
- Nhưng có thể reference trong instructions

---

## 🎯 Tổng kết

**Agentic Skills** là một công cụ mạnh mẽ để:
- ✅ Tự động hóa quy trình làm việc
- ✅ Đảm bảo code quality và consistency
- ✅ Chia sẻ kiến thức trong team
- ✅ Mở rộng khả năng của AI agent

**Bắt đầu ngay hôm nay:**
1. Đọc [Giới Thiệu](./01-gioi-thieu-agentic-skills.md)
2. Tạo [Skill Đầu Tiên](./04-tao-skill-dau-tien.md)
3. Chia sẻ với cộng đồng!

---

**Happy Coding! 🚀**

*Tài liệu được tạo bởi: Antigravity AI Assistant*  
*Ngày cập nhật: 2026-02-04*
