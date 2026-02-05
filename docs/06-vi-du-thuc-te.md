# Ví Dụ Thực Tế: Phân Tích Chi Tiết

Phân tích chi tiết các skills mẫu từ repository `antigravity-skills` để hiểu rõ cách chúng hoạt động.

---

## Ví dụ 1: git-commit-formatter (Level 1)

### Tổng quan
- **Level**: 1 (Basic Routing)
- **Khái niệm**: Pure Prompt Engineering
- **Độ phức tạp**: ⭐ (Đơn giản nhất)

### Cấu trúc
```
git-commit-formatter/
└── SKILL.md
```

### Phân tích SKILL.md

#### 1. YAML Frontmatter
```yaml
---
name: git-commit-formatter
description: Formats git commit messages according to Conventional Commits specification. Use this when the user asks to commit changes or write a commit message.
---
```

**Phân tích:**
- `name`: Rõ ràng, mô tả chức năng
- `description`: 
  - ✅ Cụ thể: "Conventional Commits specification"
  - ✅ Trigger keywords: "commit changes", "write a commit message"
  - ✅ Ngắn gọn nhưng đầy đủ

#### 2. Instructions

```markdown
## Format
`<type>[optional scope]: <description>`

## Allowed Types
- **feat**: A new feature
- **fix**: A bug fix
- **docs**: Documentation only changes
...
```

**Phân tích:**
- Cung cấp format rõ ràng
- Liệt kê tất cả types được phép
- Mỗi type có giải thích ngắn gọn

#### 3. Step-by-step Guide

```markdown
## Instructions
1. Analyze the changes to determine the primary `type`.
2. Identify the `scope` if applicable.
3. Write a concise `description` in imperative mood.
4. If there are breaking changes, add a footer starting with `BREAKING CHANGE:`.
```

**Phân tích:**
- 4 bước rõ ràng, tuần tự
- Mỗi bước có hướng dẫn cụ thể
- Đề cập edge case (breaking changes)

#### 4. Example

```markdown
## Example
`feat(auth): implement login with google`
```

**Phân tích:**
- Ví dụ ngắn gọn nhưng đầy đủ
- Thể hiện: type (feat), scope (auth), description

### Khi nào AI sử dụng skill này?

**Trigger scenarios:**
```
User: "commit these changes"
User: "write a commit message"
User: "I want to commit with message: add login"
User: "git commit -m ?"
```

**AI workflow:**
1. Nhận diện keywords: "commit"
2. Đọc `SKILL.md`
3. Phân tích changes
4. Áp dụng format: `<type>(<scope>): <description>`
5. Trả về commit message

### Ưu điểm của approach này
- ✅ Đơn giản, dễ hiểu
- ✅ Không cần dependencies
- ✅ Dễ maintain
- ✅ Hoạt động tốt cho tác vụ đơn giản

### Hạn chế
- ❌ Phụ thuộc vào AI interpretation
- ❌ Không có validation
- ❌ Có thể không consistent 100%

---

## Ví dụ 2: license-header-adder (Level 2)

### Tổng quan
- **Level**: 2 (Asset Utilization)
- **Khái niệm**: Loading Static Resources
- **Độ phức tạp**: ⭐⭐

### Cấu trúc
```
license-header-adder/
├── SKILL.md
└── resources/
    └── HEADER_TEMPLATE.txt
```

### Phân tích HEADER_TEMPLATE.txt

```
/*
 * Copyright (c) 2026 MyCompany LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * ...
 */
```

**Phân tích:**
- Template chuẩn Apache 2.0
- Sử dụng C-style comments `/* */`
- Có thể adapt cho các ngôn ngữ khác

### Phân tích SKILL.md

#### 1. Instructions với File I/O

```markdown
1. **Read the Template**:
   First, read the content of the header template file located at `resources/HEADER_TEMPLATE.txt`.
   
   ```python
   # Pseudocode for agent understanding
   template_content = view_file("resources/HEADER_TEMPLATE.txt")
   ```
```

**Phân tích:**
- Hướng dẫn AI đọc file cụ thể
- Cung cấp pseudocode để AI hiểu
- Đường dẫn relative từ skill directory

#### 2. Transformation Logic

```markdown
3. **Modify Comment Syntax**:
   - For C-style languages (Java, JS, TS, C++), keep the `/* ... */` block as is.
   - For Python, Shell, or YAML, convert the block to use `#` comments.
   - For HTML/XML, use `<!-- ... -->`.
```

**Phân tích:**
- Xử lý nhiều ngôn ngữ
- Logic transformation rõ ràng
- AI phải tự implement conversion

#### 3. Example Usage

```markdown
If the user asks to "create a python script for hello world", you should generate:

```python
# Copyright (c) 2024 Google LLC
# ... (rest of license text) ...

def main():
    print("Hello World")
```
```

**Phân tích:**
- Ví dụ cụ thể cho Python
- Thể hiện comment syntax đã convert
- Rõ ràng về placement (đầu file)

### AI Workflow

```
User: "Create a Python file for data processing"
  ↓
AI: Nhận diện "create" + "Python file"
  ↓
AI: Đọc SKILL.md
  ↓
AI: view_file("resources/HEADER_TEMPLATE.txt")
  ↓
AI: Convert /* */ → # comments
  ↓
AI: Tạo file với header + code
```

### Lợi ích của Level 2

**So với Level 1:**
- ✅ Template tách biệt → dễ update
- ✅ Reusable across nhiều files
- ✅ Consistent header format

**Trade-offs:**
- ⚠️ Phức tạp hơn một chút
- ⚠️ Cần AI transform template

---

## Ví dụ 3: json-to-pydantic (Level 3)

### Tổng quan
- **Level**: 3 (Few-Shot Learning)
- **Khái niệm**: Learning by Example
- **Độ phức tạp**: ⭐⭐⭐

### Cấu trúc
```
json-to-pydantic/
├── SKILL.md
└── examples/
    ├── input_data.json
    └── output_model.py
```

### Phân tích Examples

#### input_data.json
```json
{
  "user_id": 42,
  "username": "alice",
  "email": "alice@example.com",
  "preferences": {
    "theme": "dark",
    "notifications": true
  }
}
```

**Phân tích:**
- Đơn giản nhưng đại diện
- Có nhiều types: int, string, boolean
- Có nested object (preferences)
- Là "Golden Example"

#### output_model.py
```python
from typing import Optional
from pydantic import BaseModel

class Preferences(BaseModel):
    theme: str
    notifications: bool

class User(BaseModel):
    user_id: int
    username: str
    email: str
    preferences: Optional[Preferences] = None
```

**Phân tích:**
- Nested object → separate class
- Proper type hints
- Optional for nested object
- PascalCase class names
- snake_case field names

### Phân tích SKILL.md

#### Type Inference Rules

```markdown
2. **Infer Types**:
   - `string` -> `str`
   - `number` -> `int` or `float`
   - `boolean` -> `bool`
   - `array` -> `List[Type]`
   - `null` -> `Optional[Type]`
   - Nested Objects -> Create a separate sub-class.
```

**Phân tích:**
- Mapping rõ ràng JSON → Python
- Xử lý nested objects
- Xử lý nullable values

#### Reference to Examples

```markdown
3. **Follow the Example**:
   Review `examples/` to see how to structure the output code. Notice how nested dictionaries like `preferences` are extracted into their own class.
   
   - Input: `examples/input_data.json`
   - Output: `examples/output_model.py`
```

**Phân tích:**
- Hướng dẫn AI xem examples
- Chỉ rõ pattern quan trọng (nested → separate class)
- Explicit về input/output files

### AI Workflow với Few-Shot Learning

```
User: "Convert this JSON to Pydantic:
{
  "product_id": 123,
  "name": "Widget",
  "price": 29.99,
  "tags": ["new", "sale"]
}"
  ↓
AI: Nhận diện "Convert" + "JSON" + "Pydantic"
  ↓
AI: Đọc SKILL.md
  ↓
AI: Xem examples/input_data.json
  ↓
AI: Xem examples/output_model.py
  ↓
AI: Học pattern:
    - Field names giữ nguyên
    - Types được infer
    - Nested → separate class
    - Import từ typing, pydantic
  ↓
AI: Áp dụng pattern vào JSON mới:

from typing import List
from pydantic import BaseModel

class Product(BaseModel):
    product_id: int
    name: str
    price: float
    tags: List[str]
```

### Tại sao Few-Shot Learning hiệu quả?

**So với chỉ có rules (Level 1):**

❌ **Chỉ có rules**:
```markdown
- Use PascalCase for class names
- Import from typing and pydantic
- For nested objects, create separate classes
- Use Optional for nullable fields
- ...
(20 more rules)
```
→ Quá nhiều rules, AI dễ bỏ sót

✅ **Với examples**:
```
Xem ví dụ này → Làm tương tự
```
→ AI học pattern tốt hơn từ ví dụ

---

## Ví dụ 4: database-schema-validator (Level 4)

### Tổng quan
- **Level**: 4 (Tool Use & Validation)
- **Khái niệm**: Delegating to Deterministic Scripts
- **Độ phức tạp**: ⭐⭐⭐⭐

### Cấu trúc
```
database-schema-validator/
├── SKILL.md
└── scripts/
    └── validate_schema.py
```

### Phân tích validate_schema.py

```python
#!/usr/bin/env python3
import sys
import re

def validate_schema(filepath):
    with open(filepath, 'r') as f:
        content = f.read()
    
    errors = []
    
    # Rule 1: No DROP TABLE
    if re.search(r'\bDROP\s+TABLE\b', content, re.IGNORECASE):
        errors.append("❌ DROP TABLE statements are not allowed")
    
    # Rule 2: snake_case table names
    tables = re.findall(r'CREATE\s+TABLE\s+(\w+)', content, re.IGNORECASE)
    for table in tables:
        if not re.match(r'^[a-z][a-z0-9_]*$', table):
            errors.append(f"❌ Table '{table}' must use snake_case")
    
    # Rule 3: PRIMARY KEY required
    for table in tables:
        pattern = rf'CREATE\s+TABLE\s+{table}\s*\((.*?)\)'
        match = re.search(pattern, content, re.IGNORECASE | re.DOTALL)
        if match and 'PRIMARY KEY' not in match.group(1).upper():
            errors.append(f"❌ Table '{table}' must have a PRIMARY KEY")
    
    if errors:
        for error in errors:
            print(error)
        sys.exit(1)
    else:
        print("✅ Schema validation passed!")
        sys.exit(0)
```

**Phân tích:**

#### 1. Deterministic Logic
- Regex patterns chính xác
- Không có ambiguity
- Kết quả nhất quán 100%

#### 2. Clear Exit Codes
- `sys.exit(0)`: Success
- `sys.exit(1)`: Failure
- AI dễ dàng interpret

#### 3. Helpful Error Messages
```python
errors.append(f"❌ Table '{table}' must use snake_case")
```
- Emoji để dễ đọc
- Chỉ rõ table nào bị lỗi
- Gợi ý cách fix

### Phân tích SKILL.md

#### Critical Instruction

```markdown
1. **Do not read the file manually** to check for errors. The rules are complex and easily missed by eye.
```

**Phân tích:**
- Explicit: ĐỪNG tự validate
- Lý do: Rules phức tạp
- Ủy thác cho script

#### Script Execution

```markdown
2. **Run the Validation Script**:
   Use the `run_command` tool to execute the python script.
   
   ```bash
   python scripts/validate_schema.py <path_to_user_file>
   ```
```

**Phân tích:**
- Rõ ràng về tool cần dùng (`run_command`)
- Command cụ thể
- Placeholder cho user file

#### Output Interpretation

```markdown
3. **Interpret Output**:
   - If the script returns **exit code 0**: Tell the user the schema looks good.
   - If the script returns **exit code 1**: Report the specific error messages.
```

**Phân tích:**
- Hướng dẫn xử lý cả success và failure
- Rõ ràng về exit codes
- Chỉ dẫn report errors

### AI Workflow

```
User: "Validate this SQL schema file"
  ↓
AI: Nhận diện "validate" + "SQL schema"
  ↓
AI: Đọc SKILL.md
  ↓
AI: KHÔNG tự đọc file (theo instruction)
  ↓
AI: run_command("python scripts/validate_schema.py user_schema.sql")
  ↓
Script: Chạy validation
  ↓
Script: Return exit code + messages
  ↓
AI: Interpret kết quả:
    - Exit 0 → "✅ Schema is valid!"
    - Exit 1 → "❌ Found errors: ..."
  ↓
AI: Report to user
```

### Tại sao Level 4 quan trọng?

**Vấn đề với AI validation (Level 1-3):**
```
AI: "Hmm, table name looks like snake_case... I think?"
AI: "Maybe there's a PRIMARY KEY... not sure"
AI: "DROP TABLE might be okay in some contexts?"
```
→ Không đáng tin cậy

**Với Script validation (Level 4):**
```
Script: "Table 'UserData' does NOT match ^[a-z][a-z0-9_]*$"
Script: "EXIT CODE 1"
```
→ Chính xác 100%

---

## Ví dụ 5: adk-tool-scaffold (Level 5)

### Tổng quan
- **Level**: 5 (Composition)
- **Khái niệm**: Combining Everything
- **Độ phức tạp**: ⭐⭐⭐⭐⭐

### Cấu trúc
```
adk-tool-scaffold/
├── SKILL.md
├── scripts/
│   └── scaffold_tool.py
├── resources/
│   └── ToolTemplate.py.hbs
└── examples/
    └── WeatherTool.py
```

### Workflow phức tạp

```
User: "Create a tool to search Wikipedia"
  ↓
AI: Nhận diện "Create a tool"
  ↓
AI: Đọc SKILL.md
  ↓
AI: Extract tool name: "WikipediaSearch"
  ↓
AI: Xem examples/WeatherTool.py (để hiểu structure)
  ↓
AI: run_command("python scripts/scaffold_tool.py WikipediaSearch")
  ↓
Script: Đọc resources/ToolTemplate.py.hbs
  ↓
Script: Replace {{ToolName}} → WikipediaSearch
  ↓
Script: Tạo WikipediaSearchTool.py
  ↓
AI: Đọc file vừa tạo
  ↓
AI: Dựa vào WeatherTool.py example, implement:
    - execute() method
    - get_schema() method
    - Thêm logic search Wikipedia
  ↓
AI: Hoàn thành tool
```

### Phân tích từng component

#### 1. scaffold_tool.py (Script)
```python
def scaffold_tool(tool_name):
    # Read template
    template_path = skill_dir / "resources" / "ToolTemplate.py.hbs"
    with open(template_path, 'r') as f:
        template = f.read()
    
    # Replace placeholders
    content = template.replace("{{ToolName}}", tool_name)
    
    # Write output
    output_file = f"{tool_name}Tool.py"
    with open(output_file, 'w') as f:
        f.write(content)
```

**Chức năng:**
- Tạo boilerplate code
- Deterministic generation
- Fast và reliable

#### 2. ToolTemplate.py.hbs (Resource)
```python
class {{ToolName}}Tool(BaseTool):
    """
    TODO: Add description
    """
    
    def get_schema(self) -> Dict[str, Any]:
        return {
            # TODO: Define parameters
        }
    
    def execute(self, **kwargs) -> Any:
        # TODO: Implement logic
        raise NotImplementedError()
```

**Chức năng:**
- Cung cấp structure chuẩn
- Placeholders rõ ràng (TODO)
- Imports đầy đủ

#### 3. WeatherTool.py (Example)
```python
class WeatherTool(BaseTool):
    def get_schema(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "city": {"type": "string", ...},
                "units": {"type": "string", "enum": [...], ...}
            },
            "required": ["city"]
        }
    
    def execute(self, **kwargs) -> Any:
        city = kwargs.get("city")
        # ... actual implementation ...
        return result
```

**Chức năng:**
- Golden example
- AI học cách implement
- Real working code

### Tại sao Level 5 mạnh nhất?

**Kết hợp tất cả:**
1. **Script** (Level 4): Tạo boilerplate chính xác
2. **Template** (Level 2): Structure chuẩn
3. **Example** (Level 3): AI học cách implement
4. **Instructions** (Level 1): Orchestrate workflow

**Kết quả:**
- ✅ Tự động hóa hoàn toàn
- ✅ Chính xác cao
- ✅ Flexible (AI customize dựa trên example)
- ✅ Best developer experience

---

## So sánh 5 Levels

| Aspect | L1 | L2 | L3 | L4 | L5 |
|--------|----|----|----|----|-----|
| **Accuracy** | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Flexibility** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Complexity** | ⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Maintenance** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| **Best for** | Simple formatting | Template reuse | Pattern matching | Validation | Full automation |

---

## Bài học rút ra

1. **Chọn level phù hợp**: Không phải lúc nào cũng cần Level 5
2. **Bắt đầu đơn giản**: Level 1 → nâng cấp dần
3. **Examples > Rules**: AI học tốt hơn từ ví dụ
4. **Scripts cho accuracy**: Validation phức tạp → dùng scripts
5. **Composition cho UX**: Workflow phức tạp → kết hợp tất cả

---

**Thực hành**: Hãy thử phân tích các skills trong `antigravity-skills/skills_tutorial/` để hiểu sâu hơn!
