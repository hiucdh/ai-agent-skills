# Best Practices và Tips

Tổng hợp các best practices, tips, và kinh nghiệm thực tế khi làm việc với Agentic Skills.

---

## 1. Viết Description Hiệu quả

### Nguyên tắc STAR

**S**pecific - **T**riggerable - **A**ctionable - **R**elevant

#### ✅ Ví dụ TỐT:

```yaml
description: Formats git commit messages according to Conventional Commits specification. Use this when the user asks to commit changes or write a commit message.
```

**Tại sao tốt:**
- **Specific**: Rõ ràng về Conventional Commits
- **Triggerable**: "commit changes", "write a commit message"
- **Actionable**: "Formats git commit messages"
- **Relevant**: Liên quan trực tiếp đến tác vụ

#### ❌ Ví dụ KHÔNG TỐT:

```yaml
description: Helps with git
```

**Tại sao không tốt:**
- Quá chung chung
- Không có trigger keywords
- Không rõ làm gì

### Trigger Keywords hiệu quả

| Tác vụ | Trigger Keywords tốt |
|--------|---------------------|
| Code generation | "create", "generate", "scaffold", "new" |
| Formatting | "format", "style", "prettify", "clean up" |
| Validation | "validate", "check", "verify", "lint" |
| Documentation | "document", "add docs", "add comments" |
| Testing | "test", "unit test", "write tests" |
| Refactoring | "refactor", "improve", "optimize" |

### Template Description

```yaml
description: [Action] [Target] according to [Standard/Pattern]. Use when the user asks to [Trigger1], [Trigger2], or [Trigger3].
```

**Ví dụ:**
```yaml
description: Validates SQL schema files according to internal safety policies. Use when the user asks to validate schema, check SQL file, or review database changes.
```

---

## 2. Viết Instructions Rõ ràng

### Sử dụng Ngôn ngữ Mệnh lệnh

#### Mức độ bắt buộc:

- **MUST**: Bắt buộc phải làm
- **SHOULD**: Nên làm
- **MAY**: Có thể làm
- **MUST NOT / DO NOT**: Không được làm

#### ✅ Ví dụ TỐT:

```markdown
## Instructions

1. **You MUST read the template file first**:
   ```python
   template = view_file("resources/template.txt")
   ```

2. **You SHOULD validate the input** before processing.

3. **You MUST NOT modify** the original file directly.
```

#### ❌ Ví dụ KHÔNG TỐT:

```markdown
## Instructions

1. Maybe read the template
2. Try to validate
3. Don't change the file (or do, whatever)
```

### Chia nhỏ thành Steps

#### ✅ TỐT - Từng bước cụ thể:

```markdown
## Instructions

1. **Parse the Input**:
   - Extract function name
   - Extract parameters with types
   - Extract return type

2. **Generate Docstring**:
   - Start with brief summary
   - Add Args section
   - Add Returns section

3. **Insert Docstring**:
   - Place after function definition
   - Ensure proper indentation
```

#### ❌ KHÔNG TỐT - Quá chung chung:

```markdown
## Instructions

1. Look at the function
2. Add documentation
3. Done
```

### Cung cấp Pseudocode

Giúp AI hiểu rõ hơn về flow:

```markdown
## Instructions

1. **Read Configuration**:
   ```python
   # Pseudocode for agent understanding
   config = view_file("resources/config.yaml")
   rules = parse_yaml(config)
   ```

2. **Apply Rules**:
   ```python
   for rule in rules:
       if not validate_rule(input, rule):
           report_error(rule.name)
   ```
```

---

## 3. Chọn Level Phù hợp

### Decision Tree

```
Tác vụ của bạn cần gì?
│
├─ Chỉ cần hướng dẫn text?
│  └─ → Level 1 (Basic Routing)
│
├─ Cần template/config cố định?
│  └─ → Level 2 (Asset Utilization)
│
├─ Pattern phức tạp, dễ học từ ví dụ?
│  └─ → Level 3 (Few-Shot Learning)
│
├─ Cần validation chính xác 100%?
│  └─ → Level 4 (Tool Use)
│
└─ Cần workflow phức tạp nhiều bước?
   └─ → Level 5 (Composition)
```

### Khi nào KHÔNG nên dùng Level cao

❌ **Đừng over-engineer**:
- Nếu Level 1 đủ, đừng làm Level 5
- Complexity tăng = maintenance cost tăng
- Keep it simple!

✅ **Bắt đầu đơn giản, nâng cấp dần**:
1. Tạo Level 1 trước
2. Test kỹ
3. Nếu cần, thêm resources (→ Level 2)
4. Nếu vẫn cần, thêm examples (→ Level 3)
5. Và cứ thế...

---

## 4. Tổ chức Files và Folders

### Naming Conventions

#### Thư mục skill:
```
✅ git-commit-formatter
✅ database-schema-validator
❌ GitCommitFormatter
❌ git_commit_formatter
```

#### Files:
```
✅ SKILL.md                    # Luôn viết HOA
✅ validate_schema.py          # Scripts: snake_case
✅ scaffold-tool.sh            # Scripts: kebab-case cũng OK
✅ HEADER_TEMPLATE.txt         # Resources: mô tả rõ ràng
❌ skill.md                    # Không viết thường
❌ Script.py                   # Không PascalCase
```

### Cấu trúc thư mục chuẩn:

```
skill-name/
├── SKILL.md                   # Luôn có
├── README.md                  # Nên có (cho GitHub)
├── scripts/                   # Nếu cần
│   ├── __init__.py           # Nếu là Python package
│   ├── main_script.py
│   └── utils.py
├── examples/                  # Nếu cần
│   ├── README.md             # Giải thích ví dụ
│   ├── input/
│   │   └── example1.json
│   └── output/
│       └── example1.py
└── resources/                 # Nếu cần
    ├── templates/
    │   └── template.txt
    └── configs/
        └── config.yaml
```

---

## 5. Testing và Debugging

### Test Checklist

- [ ] **Happy Path**: Tác vụ cơ bản hoạt động
- [ ] **Edge Cases**: Các trường hợp đặc biệt
- [ ] **Error Handling**: Xử lý lỗi đúng cách
- [ ] **Different Phrasings**: Thử nhiều cách yêu cầu khác nhau

### Ví dụ Test Cases

Cho skill `git-commit-formatter`:

```
✅ Test 1: "commit these changes"
✅ Test 2: "write a commit message for this"
✅ Test 3: "I want to commit with message: add feature"
✅ Test 4: "commit" (ngắn gọn)
❌ Test 5: "save my work" (không rõ ràng)
```

### Debug khi skill không hoạt động

#### Vấn đề 1: AI không sử dụng skill

**Nguyên nhân:**
- Description không đủ rõ ràng
- Thiếu trigger keywords
- Skill không được load

**Giải pháp:**
```yaml
# Trước (không tốt)
description: Helps with commits

# Sau (tốt hơn)
description: Formats git commit messages according to Conventional Commits. Use when user asks to "commit", "write commit message", or "save changes to git".
```

#### Vấn đề 2: AI đọc skill nhưng không tuân theo

**Nguyên nhân:**
- Instructions quá mơ hồ
- Thiếu ví dụ cụ thể
- Conflict với kiến thức có sẵn của AI

**Giải pháp:**
- Thêm ví dụ Before/After rõ ràng
- Sử dụng ngôn ngữ mệnh lệnh (MUST, DO NOT)
- Thêm pseudocode

#### Vấn đề 3: Kết quả không consistent

**Nguyên nhân:**
- Phụ thuộc vào AI interpretation
- Thiếu validation

**Giải pháp:**
- Nâng cấp lên Level 4 (thêm validation script)
- Thêm examples/ để AI học pattern rõ hơn

---

## 6. Performance và Optimization

### Giữ Skills Nhỏ gọn

❌ **KHÔNG NÊN**:
```
mega-skill/
├── SKILL.md (1000 lines)
├── scripts/ (20 files)
├── examples/ (50 files)
└── resources/ (100 files)
```

✅ **NÊN**:
```
# Chia thành nhiều skills nhỏ
git-commit-formatter/
git-branch-namer/
git-pr-template/
```

### Tái sử dụng Resources

Nếu nhiều skills dùng chung resources:

```
.agent/skills/
├── _shared/                   # Thư mục chung
│   └── resources/
│       └── company_header.txt
├── python-file-creator/
│   └── SKILL.md              # Reference _shared/
└── javascript-file-creator/
    └── SKILL.md              # Reference _shared/
```

Trong SKILL.md:
```markdown
1. **Read Template**:
   ```python
   template = view_file("../_shared/resources/company_header.txt")
   ```
```

---

## 7. Documentation và Maintenance

### README.md cho mỗi Skill

```markdown
# Skill Name

Brief description

## What it does

Detailed explanation

## When to use

- Use case 1
- Use case 2

## Installation

```bash
cp -r skill-name .agent/skills/
```

## Examples

### Example 1
Input: ...
Output: ...

### Example 2
Input: ...
Output: ...

## Configuration

(If applicable)

## Troubleshooting

Common issues and solutions

## License

MIT
```

### Versioning

Sử dụng Git tags:

```bash
git tag -a v1.0.0 -m "Initial release"
git tag -a v1.1.0 -m "Add validation script"
git push --tags
```

Trong SKILL.md, thêm version:

```yaml
---
name: skill-name
version: 1.1.0
description: ...
---
```

### Changelog

Tạo `CHANGELOG.md`:

```markdown
# Changelog

## [1.1.0] - 2026-02-04
### Added
- Validation script for output
- More examples

### Fixed
- Bug in template parsing

## [1.0.0] - 2026-02-01
### Added
- Initial release
```

---

## 8. Security Best Practices

### Không hardcode Secrets

❌ **KHÔNG AN TOÀN**:
```python
# scripts/api_caller.py
API_KEY = "sk-1234567890abcdef"  # NEVER DO THIS!
```

✅ **AN TOÀN**:
```python
# scripts/api_caller.py
import os
API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise ValueError("API_KEY environment variable not set")
```

### Validate Input

Luôn validate input trong scripts:

```python
def validate_input(filepath):
    # Check file exists
    if not os.path.exists(filepath):
        print(f"Error: File {filepath} not found")
        sys.exit(1)
    
    # Check file extension
    if not filepath.endswith('.sql'):
        print("Error: File must be .sql")
        sys.exit(1)
    
    # Check file size
    if os.path.getsize(filepath) > 10_000_000:  # 10MB
        print("Error: File too large")
        sys.exit(1)
```

### Sanitize Output

Tránh injection attacks:

```python
import shlex

def safe_command(user_input):
    # ❌ UNSAFE
    os.system(f"echo {user_input}")
    
    # ✅ SAFE
    safe_input = shlex.quote(user_input)
    os.system(f"echo {safe_input}")
```

---

## 9. Collaboration và Sharing

### Chia sẻ trong Team

#### Option 1: Git Submodule
```bash
# Trong workspace
git submodule add https://github.com/team/skills.git .agent/skills/team-skills
```

#### Option 2: Package Manager
Tạo `skills.json`:
```json
{
  "skills": [
    {
      "name": "git-commit-formatter",
      "source": "https://github.com/team/skills/git-commit-formatter",
      "version": "1.0.0"
    }
  ]
}
```

### Contribute to Community

1. **Fork repository**
2. **Tạo skill mới**
3. **Test kỹ lưỡng**
4. **Viết documentation đầy đủ**
5. **Submit Pull Request**

### Skill Registry (Future)

Tưởng tượng trong tương lai:

```bash
# Install skill từ registry
agv skill install git-commit-formatter

# Search skills
agv skill search "python"

# Update skills
agv skill update --all
```

---

## 10. Common Pitfalls (Lỗi thường gặp)

### ❌ Pitfall 1: Description quá chung chung

```yaml
description: Helps with code
```

**Fix**: Cụ thể hóa
```yaml
description: Formats Python code according to PEP 8. Use when user asks to format, clean, or style Python files.
```

### ❌ Pitfall 2: Instructions quá dài

```markdown
## Instructions

1. First you need to understand that this skill is designed to help you with...
   (500 words of explanation)
```

**Fix**: Ngắn gọn, súc tích
```markdown
## Instructions

1. **Parse input**: Extract function signature
2. **Generate docstring**: Follow Google Style
3. **Insert**: Place after function def
```

### ❌ Pitfall 3: Thiếu ví dụ

```markdown
## Instructions

Generate a Pydantic model from JSON.
```

**Fix**: Thêm ví dụ cụ thể
```markdown
## Example

Input:
```json
{"name": "Alice", "age": 30}
```

Output:
```python
class User(BaseModel):
    name: str
    age: int
```
```

### ❌ Pitfall 4: Script không có error handling

```python
def process(filepath):
    with open(filepath) as f:  # Crash if file not found
        return f.read()
```

**Fix**: Xử lý lỗi
```python
def process(filepath):
    try:
        with open(filepath) as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: {filepath} not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
```

---

## Tổng kết Best Practices

1. ✅ **Description rõ ràng** với trigger keywords
2. ✅ **Instructions ngắn gọn**, từng bước
3. ✅ **Ví dụ cụ thể** Before/After
4. ✅ **Bắt đầu đơn giản**, nâng cấp dần
5. ✅ **Test kỹ lưỡng** nhiều trường hợp
6. ✅ **Documentation đầy đủ** (README, CHANGELOG)
7. ✅ **Security-aware** (no hardcoded secrets)
8. ✅ **Error handling** trong scripts
9. ✅ **Naming conventions** nhất quán
10. ✅ **Version control** với Git

---

**Remember**: A good skill is one that works reliably and is easy to understand! 🎯
