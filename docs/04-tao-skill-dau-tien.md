# Hướng Dẫn Tạo Skill Đầu Tiên

Hướng dẫn từng bước để tạo Agentic Skill đầu tiên của bạn.

---

## Bước 1: Xác định Tác vụ

### Câu hỏi cần trả lời:

1. **Tác vụ là gì?**
   - Mô tả cụ thể tác vụ bạn muốn tự động hóa
   - Ví dụ: "Format Python docstrings theo Google Style"

2. **Khi nào cần sử dụng?**
   - Xác định trigger keywords
   - Ví dụ: "khi user yêu cầu thêm docstring", "khi tạo function mới"

3. **Input và Output là gì?**
   - Input: Function code không có docstring
   - Output: Function code với docstring đầy đủ

4. **Cần level nào?**
   - Level 1: Chỉ cần hướng dẫn text
   - Level 2: Cần template
   - Level 3: Cần ví dụ
   - Level 4: Cần validation
   - Level 5: Cần workflow phức tạp

---

## Bước 2: Tạo Cấu trúc Thư mục

### Ví dụ: Tạo skill "python-docstring-formatter"

```bash
# Di chuyển vào thư mục skills
cd .agent/skills/

# Tạo thư mục skill
mkdir python-docstring-formatter
cd python-docstring-formatter

# Tạo file SKILL.md
touch SKILL.md
```

**Hoặc tạo global skill:**
```bash
mkdir -p ~/.gemini/antigravity/skills/python-docstring-formatter
cd ~/.gemini/antigravity/skills/python-docstring-formatter
touch SKILL.md
```

---

## Bước 3: Viết YAML Frontmatter

Mở `SKILL.md` và thêm frontmatter:

```yaml
---
name: python-docstring-formatter
description: Formats Python function docstrings according to Google Style Guide. Use when the user asks to add docstrings or create new Python functions.
---
```

### Tips cho description tốt:

✅ **TỐT**:
```yaml
description: Formats Python function docstrings according to Google Style Guide. Use when the user asks to add docstrings or create new Python functions.
```

❌ **KHÔNG TỐT**:
```yaml
description: Helps with Python documentation
```

**Lý do**: Description phải rõ ràng, cụ thể, và chứa trigger keywords ("add docstrings", "create new Python functions").

---

## Bước 4: Viết Hướng dẫn Chi tiết

### Template cơ bản:

```markdown
# Python Docstring Formatter Skill

This skill ensures all Python functions have properly formatted docstrings following the Google Style Guide.

## Instructions

1. **Analyze the Function**:
   - Identify function name, parameters, and return type
   - Understand what the function does

2. **Generate Docstring**:
   Follow this format:
   ```python
   def function_name(param1: type1, param2: type2) -> return_type:
       """Brief one-line summary.
       
       Detailed description if needed (optional).
       
       Args:
           param1: Description of param1
           param2: Description of param2
       
       Returns:
           Description of return value
       
       Raises:
           ExceptionType: When this exception is raised (if applicable)
       """
       # function body
   ```

3. **Placement Rules**:
   - Docstring must be the first statement after function definition
   - Use triple double-quotes `"""`
   - First line should be a brief summary (one line)
   - Leave blank line before Args/Returns sections

## Style Guidelines

- Use imperative mood ("Return the result" not "Returns the result")
- Be concise but clear
- Document all parameters and return values
- Include Raises section only if function raises exceptions

## Example

**Before**:
```python
def calculate_total(items, tax_rate):
    total = sum(items)
    return total * (1 + tax_rate)
```

**After**:
```python
def calculate_total(items: list[float], tax_rate: float) -> float:
    """Calculate total price including tax.
    
    Args:
        items: List of item prices
        tax_rate: Tax rate as decimal (e.g., 0.1 for 10%)
    
    Returns:
        Total price including tax
    """
    total = sum(items)
    return total * (1 + tax_rate)
```
```

---

## Bước 5: Test Skill

### Cách test:

1. **Lưu file SKILL.md**

2. **Khởi động lại Antigravity** (nếu cần)

3. **Yêu cầu AI thực hiện tác vụ**:
   ```
   "Hãy thêm docstring cho function này:
   
   def add(a, b):
       return a + b
   "
   ```

4. **Kiểm tra kết quả**:
   - AI có đọc SKILL.md không?
   - AI có tuân theo hướng dẫn không?
   - Kết quả có đúng format không?

### Debug nếu không hoạt động:

❌ **AI không sử dụng skill**:
- Kiểm tra `description` có đủ rõ ràng không
- Thử thêm trigger keywords cụ thể hơn
- Yêu cầu AI một cách rõ ràng hơn

❌ **AI đọc skill nhưng không tuân theo**:
- Hướng dẫn có thể quá mơ hồ
- Thêm ví dụ cụ thể
- Sử dụng ngôn ngữ mệnh lệnh (MUST, SHOULD, DO NOT)

❌ **Kết quả không đúng format**:
- Thêm ví dụ Before/After rõ ràng hơn
- Cân nhắc thêm resources/ với template
- Cân nhắc thêm scripts/ để validate

---

## Bước 6: Cải tiến Skill (Tùy chọn)

### Thêm Resources (Level 2)

Nếu cần template cố định:

```bash
mkdir resources
```

**resources/docstring_template.txt**:
```
"""{{summary}}

Args:
{{#each params}}
    {{name}}: {{description}}
{{/each}}

Returns:
    {{return_description}}
"""
```

Cập nhật SKILL.md:
```markdown
## Instructions

1. **Read Template**:
   ```python
   template = view_file("resources/docstring_template.txt")
   ```

2. **Fill Template**:
   Replace placeholders with actual values
```

### Thêm Examples (Level 3)

Nếu pattern phức tạp:

```bash
mkdir examples
```

**examples/before.py**:
```python
def complex_function(data, options, callback):
    result = process(data, options)
    callback(result)
    return result
```

**examples/after.py**:
```python
def complex_function(
    data: dict,
    options: dict,
    callback: Callable[[Any], None]
) -> Any:
    """Process data with options and invoke callback.
    
    Args:
        data: Input data dictionary
        options: Processing options
        callback: Function to call with result
    
    Returns:
        Processed result
    """
    result = process(data, options)
    callback(result)
    return result
```

### Thêm Validation Script (Level 4)

Nếu cần đảm bảo chất lượng:

```bash
mkdir scripts
```

**scripts/validate_docstring.py**:
```python
#!/usr/bin/env python3
import ast
import sys

def validate_docstring(filepath):
    with open(filepath, 'r') as f:
        tree = ast.parse(f.read())
    
    errors = []
    
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            docstring = ast.get_docstring(node)
            
            if not docstring:
                errors.append(f"❌ Function '{node.name}' missing docstring")
                continue
            
            # Check for Args section if function has parameters
            if node.args.args and 'Args:' not in docstring:
                errors.append(f"❌ Function '{node.name}' missing Args section")
            
            # Check for Returns section if function returns value
            if not (isinstance(node.returns, ast.Constant) and 
                    node.returns.value is None) and 'Returns:' not in docstring:
                errors.append(f"❌ Function '{node.name}' missing Returns section")
    
    if errors:
        for error in errors:
            print(error)
        sys.exit(1)
    else:
        print("✅ All docstrings are valid!")
        sys.exit(0)

if __name__ == '__main__':
    validate_docstring(sys.argv[1])
```

Cập nhật SKILL.md:
```markdown
## Validation

After adding docstrings, validate them:

```bash
python scripts/validate_docstring.py <file.py>
```
```

---

## Bước 7: Chia sẻ Skill

### Commit vào Git

```bash
cd .agent/skills/python-docstring-formatter
git init
git add .
git commit -m "feat: add python-docstring-formatter skill"
git remote add origin <your-repo-url>
git push -u origin main
```

### Tạo README.md

```markdown
# Python Docstring Formatter Skill

Formats Python function docstrings according to Google Style Guide.

## Installation

```bash
# Local (workspace)
cp -r python-docstring-formatter /path/to/workspace/.agent/skills/

# Global
cp -r python-docstring-formatter ~/.gemini/antigravity/skills/
```

## Usage

Simply ask the AI to add docstrings to your Python functions:

```
"Add docstrings to this function"
"Create a new Python function with proper documentation"
```

## License

MIT
```

### Chia sẻ với cộng đồng

- Đăng lên GitHub
- Chia sẻ trong Google Antigravity Community Hub
- Viết blog post về skill của bạn

---

## Checklist Hoàn chỉnh

- [ ] Xác định rõ tác vụ và use case
- [ ] Tạo thư mục skill với tên `kebab-case`
- [ ] Viết YAML frontmatter với `name` và `description` rõ ràng
- [ ] Viết Instructions chi tiết, từng bước
- [ ] Thêm ví dụ Before/After cụ thể
- [ ] Test skill với các trường hợp khác nhau
- [ ] (Tùy chọn) Thêm resources/ nếu cần templates
- [ ] (Tùy chọn) Thêm examples/ nếu pattern phức tạp
- [ ] (Tùy chọn) Thêm scripts/ nếu cần validation
- [ ] Tạo README.md cho skill
- [ ] Commit vào Git
- [ ] Chia sẻ với cộng đồng

---

## Tips và Best Practices

### 1. Description là chìa khóa
- Dành thời gian viết description tốt
- Bao gồm trigger keywords cụ thể
- Test với nhiều cách yêu cầu khác nhau

### 2. Hướng dẫn phải rõ ràng
- Sử dụng ngôn ngữ mệnh lệnh (MUST, SHOULD, DO NOT)
- Chia thành các bước nhỏ, dễ theo
- Cung cấp ví dụ code cụ thể

### 3. Ví dụ quan trọng hơn lời giải thích
- AI học tốt từ ví dụ
- Thêm Before/After rõ ràng
- Chọn ví dụ đại diện

### 4. Bắt đầu đơn giản
- Không cần ngay Level 5
- Bắt đầu với Level 1, cải tiến dần
- Chỉ thêm complexity khi cần thiết

### 5. Test kỹ lưỡng
- Test với nhiều input khác nhau
- Test edge cases
- Nhờ người khác test

---

## Ví dụ Skills khác có thể tạo

### Development
- `api-endpoint-generator`: Tạo REST API endpoints
- `test-case-generator`: Tạo unit tests
- `error-handler-wrapper`: Thêm error handling
- `logging-injector`: Thêm logging statements

### Documentation
- `readme-generator`: Tạo README.md
- `changelog-formatter`: Format CHANGELOG.md
- `api-doc-generator`: Tạo API documentation

### Code Quality
- `code-reviewer`: Review code theo checklist
- `security-scanner`: Scan security issues
- `performance-optimizer`: Suggest optimizations

### DevOps
- `dockerfile-generator`: Tạo Dockerfile
- `ci-pipeline-creator`: Tạo CI/CD config
- `k8s-manifest-generator`: Tạo Kubernetes manifests

---

**Bắt đầu tạo skill đầu tiên của bạn ngay hôm nay! 🚀**
