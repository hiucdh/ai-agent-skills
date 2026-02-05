# Agentic Skills - Cheat Sheet

Tài liệu tham khảo nhanh cho Agentic Skills.

---

## 🎯 Cấu trúc cơ bản

```
skill-name/
├── SKILL.md              # [BẮT BUỘC]
├── scripts/              # [Level 4+]
├── examples/             # [Level 3+]
└── resources/            # [Level 2+]
```

---

## 📝 Template SKILL.md tối thiểu

```markdown
---
name: skill-name
description: Mô tả ngắn gọn. Use when user asks to [trigger keywords].
---

# Skill Name

Brief description

## Instructions

1. **Step 1**: Do something
2. **Step 2**: Do something else
3. **Step 3**: Complete

## Example

Input: ...
Output: ...
```

---

## 🎚️ 5 Levels - Chọn nhanh

| Cần gì? | Level | Thêm gì? |
|---------|-------|----------|
| Chỉ hướng dẫn text | 1 | Chỉ SKILL.md |
| Template/config | 2 | + resources/ |
| Học từ ví dụ | 3 | + examples/ |
| Validation chính xác | 4 | + scripts/ |
| Workflow phức tạp | 5 | Tất cả |

---

## ✍️ Viết Description tốt

### Template:
```yaml
description: [Action] [Target] according to [Standard]. Use when user asks to [Trigger1], [Trigger2], or [Trigger3].
```

### ✅ TỐT:
```yaml
description: Formats git commit messages according to Conventional Commits. Use when user asks to commit, write commit message, or save to git.
```

### ❌ KHÔNG TỐT:
```yaml
description: Helps with git
```

---

## 🔑 Trigger Keywords hiệu quả

| Tác vụ | Keywords |
|--------|----------|
| Generate | "create", "generate", "scaffold", "new" |
| Format | "format", "style", "prettify", "clean" |
| Validate | "validate", "check", "verify", "lint" |
| Document | "document", "add docs", "add comments" |
| Test | "test", "unit test", "write tests" |

---

## 📋 Instructions Best Practices

### Sử dụng ngôn ngữ mệnh lệnh:
- **MUST**: Bắt buộc
- **SHOULD**: Nên làm
- **MAY**: Có thể làm
- **MUST NOT**: Không được làm

### Chia thành steps nhỏ:
```markdown
## Instructions

1. **Parse Input**:
   - Extract X
   - Extract Y

2. **Process**:
   - Do A
   - Do B

3. **Output**:
   - Format as Z
```

### Thêm pseudocode:
```markdown
1. **Read File**:
   ```python
   content = view_file("resources/template.txt")
   ```
```

---

## 🧪 Testing Checklist

- [ ] Happy path hoạt động
- [ ] Edge cases được xử lý
- [ ] Error handling đúng
- [ ] Thử nhiều cách yêu cầu khác nhau

---

## 🐛 Debug nhanh

### Vấn đề: AI không dùng skill
**Fix**: Cải thiện description, thêm trigger keywords

### Vấn đề: AI đọc nhưng không tuân theo
**Fix**: Thêm ví dụ cụ thể, dùng ngôn ngữ mệnh lệnh

### Vấn đề: Kết quả không consistent
**Fix**: Nâng lên Level 4 (thêm validation script)

---

## 📦 Cài đặt nhanh

### Local (workspace):
```bash
cp -r skill-name .agent/skills/
```

### Global:
```bash
cp -r skill-name ~/.gemini/antigravity/skills/
```

---

## 🔒 Security Checklist

- [ ] Không hardcode secrets
- [ ] Validate input trong scripts
- [ ] Sanitize output
- [ ] Sử dụng environment variables

---

## 📏 Naming Conventions

| Item | Format | Example |
|------|--------|---------|
| Skill folder | kebab-case | `git-commit-formatter` |
| SKILL.md | UPPERCASE | `SKILL.md` |
| Scripts | snake_case | `validate_schema.py` |
| Resources | Descriptive | `HEADER_TEMPLATE.txt` |

---

## 🚀 Quick Commands

### Tạo skill mới:
```bash
mkdir -p .agent/skills/my-skill
cd .agent/skills/my-skill
touch SKILL.md
```

### Copy skill mẫu:
```bash
cp -r antigravity-skills/skills_tutorial/git-commit-formatter .agent/skills/
```

### Test skill:
```
# Trong Antigravity IDE
"[Yêu cầu liên quan đến skill]"
```

---

## 💡 Tips nhanh

1. **Bắt đầu đơn giản**: Level 1 → nâng cấp dần
2. **Examples > Rules**: AI học tốt hơn từ ví dụ
3. **Scripts cho accuracy**: Validation → dùng scripts
4. **Test kỹ**: Nhiều cách yêu cầu khác nhau
5. **Document đầy đủ**: README + CHANGELOG

---

## 🌟 Tài nguyên Mở rộng (Pro)
 
 ### High-Density Skills (Standard)
 > **Ưu điểm**: Tiết kiệm Tokens, Chuẩn hóa
 
 | Item | High-Density Rule |
 |------|-------------------|
 | **Size** | Max 70 lines |
 | **Style** | Imperative ("Do X", not "You should do X") |
 | **Structure** | `SKILL.md` (Core) + `references/` (Details) |
 | **Access** | `npx agent-skills-standard` |
 
 ### Awesome Skills (Collection)
 > **Ưu điểm**: Đa dạng, Số lượng lớn
 
 | Item | Info |
 |------|------|
 | **Size** | 630+ Skills |
 | **Install** | `npx antigravity-awesome-skills` |
 | **Use** | Web, Security, AI, Game Dev... |
 
 ---
 
 ## 📚 Đọc thêm

- [Giới Thiệu](./docs/01-gioi-thieu-agentic-skills.md)
- [Cấu Trúc](./docs/02-cau-truc-skill.md)
- [5 Cấp Độ](./docs/03-5-cap-do-skills.md)
- [Tạo Skill Đầu Tiên](./docs/04-tao-skill-dau-tien.md)
- [Best Practices](./docs/05-best-practices.md)
- [Ví Dụ Thực Tế](./docs/06-vi-du-thuc-te.md)

---

**In ra và dán lên tường! 📌**
