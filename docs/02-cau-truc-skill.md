# Cấu Trúc Chi Tiết của một Skill

## Tổng quan

Mỗi Agentic Skill là một thư mục độc lập chứa tất cả các thành phần cần thiết để AI agent có thể thực hiện một tác vụ chuyên biệt.

## Cấu trúc thư mục chuẩn

```
skill-name/
├── SKILL.md                    # [BẮT BUỘC] File hướng dẫn chính
├── scripts/                    # [TÙY CHỌN] Thư mục chứa scripts
│   ├── script1.py
│   └── script2.sh
├── examples/                   # [TÙY CHỌN] Thư mục chứa ví dụ
│   ├── input_example.json
│   └── output_example.py
└── resources/                  # [TÙY CHỌN] Thư mục chứa tài nguyên
    ├── template.txt
    └── config.yaml
```

## File SKILL.md (Bắt buộc)

### 1. YAML Frontmatter

Phần đầu file phải có YAML frontmatter với 2 trường bắt buộc:

```yaml
---
name: skill-name
description: Mô tả ngắn gọn khi nào sử dụng skill này
---
```

#### Trường `name`
- **Mục đích**: Định danh duy nhất cho skill
- **Quy tắc**: 
  - Sử dụng `kebab-case` (chữ thường, ngăn cách bằng dấu gạch ngang)
  - Nên trùng với tên thư mục
  - Ví dụ: `git-commit-formatter`, `license-header-adder`

#### Trường `description`
- **Mục đích**: Giúp AI agent nhận biết khi nào cần sử dụng skill
- **Quy tắc**:
  - Mô tả rõ ràng, cụ thể
  - Nêu rõ trigger keywords (từ khóa kích hoạt)
  - Độ dài: 1-2 câu
  - Ví dụ tốt: "Formats git commit messages according to Conventional Commits specification. Use this when the user asks to commit changes or write a commit message."
  - Ví dụ không tốt: "Helps with git commits" (quá chung chung)

### 2. Nội dung Markdown

Sau frontmatter là nội dung hướng dẫn chi tiết, nên bao gồm:

#### a. Tiêu đề và Giới thiệu
```markdown
# Tên Skill

Mô tả ngắn gọn về mục đích và chức năng của skill.
```

#### b. Phần Instructions (Hướng dẫn)
```markdown
## Instructions

1. **Bước 1**: Mô tả chi tiết
   - Chi tiết con 1
   - Chi tiết con 2
   
2. **Bước 2**: Mô tả chi tiết
   ```bash
   # Ví dụ command nếu cần
   python script.py --arg value
   ```

3. **Bước 3**: Mô tả chi tiết
```

**Lưu ý quan trọng**:
- Sử dụng ngôn ngữ mệnh lệnh rõ ràng (MUST, SHOULD, DO NOT)
- Cung cấp ví dụ code/command cụ thể
- Giải thích rõ input và output mong đợi

#### c. Phần Examples (Ví dụ)
```markdown
## Example Usage

User: "Tạo một file Python hello world"
Agent: 
1. Đọc template từ resources/
2. Tạo file với nội dung...
```

#### d. Phần bổ sung (nếu cần)
- **Policies**: Các quy tắc bắt buộc phải tuân theo
- **Style Guidelines**: Hướng dẫn về phong cách code
- **Edge Cases**: Xử lý các trường hợp đặc biệt
- **Troubleshooting**: Xử lý lỗi thường gặp

## Thư mục scripts/ (Tùy chọn)

### Mục đích
Chứa các scripts thực thi logic phức tạp hoặc cần độ chính xác cao.

### Khi nào sử dụng
- Validation logic phức tạp
- Xử lý dữ liệu cần độ chính xác 100%
- Tác vụ không thể thực hiện bằng prompt engineering

### Ví dụ
```python
# scripts/validate_schema.py
import sys
import re

def validate_sql_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Check for DROP TABLE
    if 'DROP TABLE' in content.upper():
        print("ERROR: DROP TABLE statements are not allowed")
        sys.exit(1)
    
    # Check for snake_case table names
    tables = re.findall(r'CREATE TABLE (\w+)', content, re.IGNORECASE)
    for table in tables:
        if not re.match(r'^[a-z_]+$', table):
            print(f"ERROR: Table '{table}' must use snake_case")
            sys.exit(1)
    
    print("✓ Schema validation passed")
    sys.exit(0)

if __name__ == '__main__':
    validate_sql_file(sys.argv[1])
```

### Best Practices
- Sử dụng exit codes rõ ràng (0 = success, 1 = error)
- In ra thông báo lỗi cụ thể
- Xử lý exceptions gracefully
- Viết docstring và comments

## Thư mục examples/ (Tùy chọn)

### Mục đích
Cung cấp "Golden Examples" - các ví dụ mẫu để AI học theo.

### Khi nào sử dụng
- Tác vụ phức tạp khó mô tả bằng lời
- Pattern matching và transformation
- Few-shot learning

### Cấu trúc điển hình
```
examples/
├── input_data.json          # Input mẫu
└── output_model.py          # Output mong đợi
```

### Ví dụ: JSON to Pydantic

**examples/input_data.json**:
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

**examples/output_model.py**:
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

### Best Practices
- Chọn ví dụ đại diện, bao quát nhiều trường hợp
- Giữ ví dụ đơn giản nhưng đầy đủ
- Đặt tên file rõ ràng (input/output, before/after)
- Thêm comments giải thích nếu cần

## Thư mục resources/ (Tùy chọn)

### Mục đích
Lưu trữ các tài nguyên tĩnh như templates, configs, data files.

### Khi nào sử dụng
- Templates cần được tái sử dụng
- Configuration files
- Static data (danh sách, mapping tables)

### Ví dụ

**resources/HEADER_TEMPLATE.txt**:
```
/*
 * Copyright (c) 2026 MyCompany LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * ...
 */
```

**resources/config.yaml**:
```yaml
naming_conventions:
  tables: snake_case
  columns: snake_case
  indexes: idx_tablename_columnname

validation_rules:
  - no_drop_statements
  - require_primary_key
  - enforce_naming
```

### Best Practices
- Sử dụng định dạng phù hợp (.txt, .yaml, .json)
- Đặt tên file mô tả rõ nội dung
- Thêm comments trong file nếu cần
- Giữ files nhỏ gọn, tập trung

## Quy tắc đặt tên

### Tên thư mục skill
- **Format**: `kebab-case`
- **Ví dụ**: `git-commit-formatter`, `database-schema-validator`
- **Tránh**: `GitCommitFormatter`, `git_commit_formatter`

### Tên files
- **SKILL.md**: Luôn viết HOA
- **Scripts**: `snake_case.py`, `kebab-case.sh`
- **Resources**: Mô tả rõ ràng, ví dụ: `HEADER_TEMPLATE.txt`, `naming_rules.yaml`
- **Examples**: Mô tả input/output, ví dụ: `input_data.json`, `output_model.py`

## Checklist tạo Skill mới

- [ ] Tạo thư mục với tên `kebab-case`
- [ ] Tạo file `SKILL.md` với YAML frontmatter đầy đủ
- [ ] Viết `description` rõ ràng với trigger keywords
- [ ] Viết Instructions chi tiết, từng bước
- [ ] Thêm ví dụ sử dụng cụ thể
- [ ] (Nếu cần) Tạo thư mục `scripts/` với scripts cần thiết
- [ ] (Nếu cần) Tạo thư mục `examples/` với golden examples
- [ ] (Nếu cần) Tạo thư mục `resources/` với templates/configs
- [ ] Test skill bằng cách yêu cầu AI thực hiện tác vụ
- [ ] Kiểm tra AI có đọc và tuân theo hướng dẫn đúng không

## Ví dụ hoàn chỉnh

Xem các skills mẫu trong `antigravity-skills/skills_tutorial/`:
- **Level 1**: `git-commit-formatter` - Chỉ có SKILL.md
- **Level 2**: `license-header-adder` - Có resources/
- **Level 3**: `json-to-pydantic` - Có examples/
- **Level 4**: `database-schema-validator` - Có scripts/
- **Level 5**: `adk-tool-scaffold` - Có đầy đủ scripts/, examples/, resources/

---

**Tip**: Bắt đầu với Level 1 (chỉ SKILL.md), sau đó dần dần thêm các thành phần khác khi cần thiết!
