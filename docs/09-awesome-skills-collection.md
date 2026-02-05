# Thư viện Antigravity Awesome Skills

## 🌌 Giới thiệu

**Antigravity Awesome Skills** là bộ thư viện khổng lồ chứa hơn **630+ Agentic Skills** chất lượng cao, thiết kế để hoạt động trên mọi AI Coding Assistant hiện đại, bao gồm **Antigravity IDE**, Claude Code, Cursor, và Gemini CLI.

Khác với `agent-skills-standard` tập trung vào sự tối ưu và chuẩn mực (High-Density), `antigravity-awesome-skills` tập trung vào **số lượng**, **sự đa dạng** và **tính tiện dụng** với các gói kỹ năng (Bundles) theo vai trò.

---

## 🚀 Đặc điểm nổi bật

1.  **Quy mô lớn**: Hơn 631 skills bao phủ mọi lĩnh vực (Security, Web, AI, DevOps, Architecture...).
2.  **Đa nền tảng**: Hỗ trợ chính thức cho Antigravity IDE (Red badge).
3.  **Bundle theo vai trò**: Cung cấp các "Starter Packs" giúp bạn setup nhanh môi trường làm việc theo role (Web Dev, Security Engineer, AI Architect...).
4.  **Universal Invocation**: Cú pháp gọi thống nhất `Use skill...`.

---

## 📦 Cài đặt cho Antigravity IDE

Cách đơn giản nhất để sử dụng thư viện này là cài đặt trực tiếp vào thư mục `.agent/skills/` của workspace.

### Option A: Dùng npx (Khuyên dùng)

```bash
# Cài đặt vào thư mục mặc định ~/.agent/skills (Universal)
npx antigravity-awesome-skills

# Cài đặt vào thư mục hiện tại (Workspace specific)
npx antigravity-awesome-skills --path .agent/skills
```

### Option B: Clone thủ công

```bash
# Clone vào .agent/skills
git clone https://github.com/sickn33/antigravity-awesome-skills.git .agent/skills
```

> **Lưu ý**: Do số lượng skills rất lớn, việc clone toàn bộ có thể tốn dung lượng và thời gian index. Bạn nên cân nhắc chỉ copy những thư mục skills bạn thực sự cần vào `.agent/skills/`.

---

## 🎁 Các gói Skills (Bundles) tiêu biểu

Thay vì tìm kiếm trong 600+ skills, bạn nên bắt đầu với các gói theo vai trò:

### 1. 🚀 Essentials (Cơ bản - Nên cài trước)
Bộ kỹ năng nền tảng cho mọi developer.
- `concise-planning`: Lập kế hoạch ngắn gọn.
- `lint-and-validate`: Tự động lint code.
- `git-pushing`: Quy trình git an toàn.
- `systematic-debugging`: Quy trình debug hệ thống.

### 2. 🌐 Web Wizard (Cho Web Dev)
- `frontend-design`: UI guidelines.
- `react-best-practices`: Tối ưu React & Next.js.
- `tailwind-patterns`: Các pattern Tailwind CSS.
- `seo-audit`: Kiểm tra SEO.

### 3. 🛡️ Security Engineer (Cho Hacker/Pentester)
- `ethical-hacking-methodology`: Quy trình ethical hacking.
- `top-web-vulnerabilities`: Kiểm tra lỗ hổng OWASP.
- `cloud-penetration-testing`: Pentest AWS/Cloud.

### 4. 🤖 Agent Architect (Cho AI/LLM Dev)
- `prompt-engineering`: Kỹ thuật prompt nâng cao.
- `rag-engineer`: Xây dựng hệ thống RAG.
- `langgraph`: Xây dựng agent workflows.

---

## 💡 Cách sử dụng trong Antigravity

Sau khi cài đặt skills vào `.agent/skills/`, bạn có thể gọi chúng ngay trong khung chat của Antigravity (Agent Mode):

**Cú pháp:**
```text
(Agent Mode) Use the @brainstorming skill to help me plan a SaaS.
```
Hoặc:
```text
Run @lint-and-validate on this file.
```

---

## ⚖️ So sánh với các tài nguyên khác

| Đặc điểm | Antigravity Classic (Tutorial) | Agent Skills Standard (Pro) | Awesome Skills (Collection) |
| :--- | :--- | :--- | :--- |
| **Mục đích** | Học tập, Demo | Chuẩn hóa, Production, Team | Thư viện đa dụng, Tham khảo |
| **Số lượng** | Ít (~5) | Trung bình (200+) | **Rất nhiều (600+)** |
| **Token Cost** | Cao | **Rất thấp (Tối ưu)** | Trung bình |
| **Độ khó** | Dễ | Cao | Trung bình |
| **Khi nào dùng** | Khi mới bắt đầu tìm hiểu | Khi làm dự án lớn, cần chuẩn team | Khi cần tìm skill cụ thể cho task |

### Lời khuyên
- Dùng **Awesome Skills** như một "siêu thị": vào tìm đúng thứ mình cần và mang về dùng.
- Dùng **Standard Skills** như "quy tắc công ty": để đảm bảo code quality và performance lâu dài.

---

## 🔗 Tài nguyên

- **Repository**: [sickn33/antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills)
- **Danh sách đầy đủ (Catalog)**: [CATALOG.md](https://github.com/sickn33/antigravity-awesome-skills/blob/main/CATALOG.md)
- **Starter Packs**: [BUNDLES.md](https://github.com/sickn33/antigravity-awesome-skills/blob/main/docs/BUNDLES.md)
