# 5 Cấp Độ Phát Triển Skills

Repository `antigravity-skills` giới thiệu một lộ trình học tập từ đơn giản đến phức tạp qua 5 cấp độ (levels). Mỗi level giới thiệu một khái niệm mới và xây dựng dựa trên kiến thức của level trước.

---

## Level 1: Basic Routing (Định tuyến cơ bản)

### Khái niệm
**Pure Prompt Engineering** - Chỉ sử dụng hướng dẫn text thuần túy để điều khiển hành vi của AI.

### Skill mẫu: `git-commit-formatter`

#### Mục đích
Format commit messages theo chuẩn Conventional Commits.

#### Cấu trúc
```
git-commit-formatter/
└── SKILL.md
```

#### Nội dung SKILL.md
```yaml
---
name: git-commit-formatter
description: Formats git commit messages according to Conventional Commits specification. Use this when the user asks to commit changes or write a commit message.
---

# Git Commit Formatter Skill

When writing a git commit message, you MUST follow the Conventional Commits specification.

## Format
`<type>[optional scope]: <description>`

## Allowed Types
- **feat**: A new feature
- **fix**: A bug fix
- **docs**: Documentation only changes
- **style**: Changes that do not affect the meaning of the code
- **refactor**: A code change that neither fixes a bug nor adds a feature
- **perf**: A code change that improves performance
- **test**: Adding missing tests or correcting existing tests
- **chore**: Changes to the build process or auxiliary tools

## Instructions
1. Analyze the changes to determine the primary `type`.
2. Identify the `scope` if applicable (e.g., specific component or file).
3. Write a concise `description` in imperative mood (e.g., "add feature" not "added feature").
4. If there are breaking changes, add a footer starting with `BREAKING CHANGE:`.

## Example
`feat(auth): implement login with google`
```

#### Khi nào sử dụng Level 1
- Tác vụ đơn giản, chỉ cần hướng dẫn text
- Không cần tài nguyên bên ngoài
- Logic có thể mô tả hoàn toàn bằng lời

#### Ưu điểm
- Đơn giản, dễ tạo
- Không cần dependencies
- Dễ maintain

#### Hạn chế
- Không tái sử dụng được templates
- Phụ thuộc vào khả năng hiểu của AI
- Khó đảm bảo consistency 100%

---

## Level 2: Asset Utilization (Sử dụng tài nguyên)

### Khái niệm
**Loading Static Resources** - Đọc và sử dụng các tài nguyên tĩnh như templates, configs.

### Skill mẫu: `license-header-adder`

#### Mục đích
Thêm Apache 2.0 license header vào đầu source files.

#### Cấu trúc
```
license-header-adder/
├── SKILL.md
└── resources/
    └── HEADER_TEMPLATE.txt
```

#### Workflow
1. AI đọc file `SKILL.md`
2. SKILL.md hướng dẫn AI đọc `resources/HEADER_TEMPLATE.txt`
3. AI sử dụng nội dung template để thêm vào file mới

#### Đoạn code quan trọng trong SKILL.md
```markdown
## Instructions

1. **Read the Template**:
   First, read the content of the header template file located at `resources/HEADER_TEMPLATE.txt`.
   
   ```python
   # Pseudocode for agent understanding
   template_content = view_file("resources/HEADER_TEMPLATE.txt")
   ```

2. **Prepend to File**:
   When creating a new file (e.g., `.py`, `.java`, `.js`), prepend the `target_file` content with the template content.

3. **Modify Comment Syntax**:
   - For C-style languages (Java, JS, TS, C++), keep the `/* ... */` block as is.
   - For Python, Shell, or YAML, convert the block to use `#` comments.
   - For HTML/XML, use `<!-- ... -->`.
```

#### Khi nào sử dụng Level 2
- Cần tái sử dụng templates
- Có nội dung chuẩn cần áp dụng nhiều lần
- Muốn tách biệt content và logic

#### Ưu điểm
- Templates dễ cập nhật
- Tái sử dụng cao
- Tách biệt concerns

#### Hạn chế
- Vẫn phụ thuộc vào AI để transform template
- Chưa có validation logic

---

## Level 3: Few-Shot Learning (Học từ ví dụ)

### Khái niệm
**Learning by Example** - Sử dụng "Golden Examples" thay vì hướng dẫn phức tạp.

### Skill mẫu: `json-to-pydantic`

#### Mục đích
Chuyển đổi JSON thành Pydantic models.

#### Cấu trúc
```
json-to-pydantic/
├── SKILL.md
└── examples/
    ├── input_data.json
    └── output_model.py
```

#### Workflow
1. User cung cấp JSON data
2. AI đọc `SKILL.md`
3. AI xem ví dụ trong `examples/`
4. AI áp dụng pattern từ ví dụ vào JSON của user

#### Ví dụ Input/Output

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

#### Đoạn code quan trọng trong SKILL.md
```markdown
## Instructions

1. **Analyze the Input**: Look at the JSON object provided by the user.
2. **Infer Types**:
   - `string` -> `str`
   - `number` -> `int` or `float`
   - `boolean` -> `bool`
   - `array` -> `List[Type]`
   - `null` -> `Optional[Type]`
   - Nested Objects -> Create a separate sub-class.
   
3. **Follow the Example**:
   Review `examples/` to see how to structure the output code. Notice how nested dictionaries like `preferences` are extracted into their own class.
   
   - Input: `examples/input_data.json`
   - Output: `examples/output_model.py`
```

#### Khi nào sử dụng Level 3
- Pattern phức tạp khó mô tả bằng lời
- Có ví dụ cụ thể rõ ràng
- Muốn AI học theo pattern thay vì rules

#### Ưu điểm
- Dễ hiểu hơn hướng dẫn dài
- AI học pattern tốt hơn từ ví dụ
- Linh hoạt với variations

#### Hạn chế
- Cần chọn ví dụ đại diện tốt
- Vẫn có thể sai với edge cases
- Không có validation

---

## Level 4: Tool Use & Validation (Sử dụng công cụ)

### Khái niệm
**Delegating to Deterministic Scripts** - Ủy thác logic phức tạp cho scripts để đảm bảo độ chính xác 100%.

### Skill mẫu: `database-schema-validator`

#### Mục đích
Validate SQL schema files theo các quy tắc an toàn và naming conventions.

#### Cấu trúc
```
database-schema-validator/
├── SKILL.md
└── scripts/
    └── validate_schema.py
```

#### Workflow
1. User cung cấp SQL file
2. AI đọc `SKILL.md`
3. AI chạy `scripts/validate_schema.py` với SQL file
4. Script trả về exit code và error messages
5. AI báo cáo kết quả cho user

#### Script validate_schema.py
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
    
    # Rule 3: Every table must have PRIMARY KEY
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

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python validate_schema.py <schema_file.sql>")
        sys.exit(1)
    validate_schema(sys.argv[1])
```

#### Đoạn code quan trọng trong SKILL.md
```markdown
## Instructions

1. **Do not read the file manually** to check for errors. The rules are complex and easily missed by eye.
2. **Run the Validation Script**:
   Use the `run_command` tool to execute the python script provided in the `scripts/` folder against the user's file.
   
   ```bash
   python scripts/validate_schema.py <path_to_user_file>
   ```

3. **Interpret Output**:
   - If the script returns **exit code 0**: Tell the user the schema looks good.
   - If the script returns **exit code 1**: Report the specific error messages printed by the script to the user and suggest fixes.
```

#### Khi nào sử dụng Level 4
- Cần validation chính xác 100%
- Logic phức tạp, nhiều rules
- Không thể tin tưởng AI hoàn toàn

#### Ưu điểm
- Độ chính xác cao
- Deterministic (kết quả nhất quán)
- Dễ test và debug scripts

#### Hạn chế
- Cần viết và maintain scripts
- Phụ thuộc vào môi trường runtime

---

## Level 5: Composition (Kết hợp toàn diện)

### Khái niệm
**Combining Scripts, Templates, and Examples** - Kết hợp tất cả các kỹ thuật trước đó để tạo một workflow hoàn chỉnh.

### Skill mẫu: `adk-tool-scaffold`

#### Mục đích
Scaffold một ADK Tool class hoàn chỉnh từ đầu.

#### Cấu trúc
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

#### Workflow phức tạp
1. User yêu cầu tạo tool (ví dụ: "WikipediaSearch")
2. AI đọc `SKILL.md`
3. AI xem `examples/WeatherTool.py` để hiểu cấu trúc
4. AI chạy `scripts/scaffold_tool.py WikipediaSearch`
5. Script tạo file từ `resources/ToolTemplate.py.hbs`
6. AI edit file để thêm logic cụ thể dựa trên example

#### Script scaffold_tool.py
```python
#!/usr/bin/env python3
import sys
import os
from pathlib import Path

def scaffold_tool(tool_name):
    # Read template
    skill_dir = Path(__file__).parent.parent
    template_path = skill_dir / "resources" / "ToolTemplate.py.hbs"
    
    with open(template_path, 'r') as f:
        template = f.read()
    
    # Replace placeholders
    content = template.replace("{{ToolName}}", tool_name)
    
    # Write output
    output_file = f"{tool_name}Tool.py"
    with open(output_file, 'w') as f:
        f.write(content)
    
    print(f"✅ Created {output_file}")
    print(f"📝 Next: Edit the file to implement execute() and get_schema()")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python scaffold_tool.py <ToolName>")
        sys.exit(1)
    scaffold_tool(sys.argv[1])
```

#### Template ToolTemplate.py.hbs
```python
from typing import Any, Dict
from adk.tools import BaseTool

class {{ToolName}}Tool(BaseTool):
    """
    TODO: Add description for {{ToolName}}Tool
    """
    
    def get_name(self) -> str:
        return "{{ToolName}}"
    
    def get_description(self) -> str:
        return "TODO: Describe what this tool does"
    
    def get_schema(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                # TODO: Define input parameters
                "query": {
                    "type": "string",
                    "description": "TODO: Describe this parameter"
                }
            },
            "required": ["query"]
        }
    
    def execute(self, **kwargs) -> Any:
        # TODO: Implement the tool logic
        query = kwargs.get("query")
        raise NotImplementedError("Tool logic not yet implemented")
```

#### Example WeatherTool.py
```python
from typing import Any, Dict
import requests
from adk.tools import BaseTool

class WeatherTool(BaseTool):
    """Fetches current weather for a given city"""
    
    def get_name(self) -> str:
        return "Weather"
    
    def get_description(self) -> str:
        return "Get current weather information for a city"
    
    def get_schema(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "Name of the city"
                },
                "units": {
                    "type": "string",
                    "enum": ["metric", "imperial"],
                    "description": "Temperature units",
                    "default": "metric"
                }
            },
            "required": ["city"]
        }
    
    def execute(self, **kwargs) -> Any:
        city = kwargs.get("city")
        units = kwargs.get("units", "metric")
        
        # Call weather API
        api_key = os.getenv("WEATHER_API_KEY")
        url = f"https://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "units": units, "appid": api_key}
        
        response = requests.get(url, params=params)
        data = response.json()
        
        return {
            "temperature": data["main"]["temp"],
            "description": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"]
        }
```

#### Khi nào sử dụng Level 5
- Workflow phức tạp, nhiều bước
- Cần kết hợp generation, validation, và customization
- Muốn tạo "batteries-included" experience

#### Ưu điểm
- Tự động hóa hoàn toàn
- Kết hợp ưu điểm của tất cả levels
- Trải nghiệm người dùng tốt nhất

#### Hạn chế
- Phức tạp để tạo và maintain
- Cần nhiều thành phần phối hợp

---

## So sánh các Levels

| Level | Khái niệm | Components | Độ phức tạp | Độ chính xác | Use case |
|-------|-----------|------------|-------------|--------------|----------|
| 1 | Prompt Engineering | SKILL.md | ⭐ | ⭐⭐⭐ | Simple formatting |
| 2 | Static Resources | + resources/ | ⭐⭐ | ⭐⭐⭐ | Template reuse |
| 3 | Few-Shot Learning | + examples/ | ⭐⭐⭐ | ⭐⭐⭐⭐ | Pattern matching |
| 4 | Tool Use | + scripts/ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Validation |
| 5 | Composition | All above | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Full automation |

## Lộ trình học tập đề xuất

1. **Bắt đầu với Level 1**: Tạo một skill đơn giản chỉ có SKILL.md
2. **Thử Level 2**: Thêm resources/ khi cần templates
3. **Thực hành Level 3**: Tạo examples/ cho pattern learning
4. **Nâng cao Level 4**: Viết scripts/ cho validation
5. **Tổng hợp Level 5**: Kết hợp tất cả khi cần workflow phức tạp

---

**Lưu ý**: Không phải skill nào cũng cần đến Level 5. Chọn level phù hợp với độ phức tạp của tác vụ!
