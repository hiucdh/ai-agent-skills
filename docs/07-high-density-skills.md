# High-Density Skills - Chuẩn Chuyên Nghiệp

## 📖 Giới thiệu

Sau khi tìm hiểu về **Agentic Skills** cơ bản (từ repository `antigravity-skills`), chúng ta sẽ khám phá một chuẩn cao hơn: **High-Density Skills** từ project `agent-skills-standard`.

### Sự khác biệt chính

| Aspect | Antigravity Skills | Agent Skills Standard |
|--------|-------------------|----------------------|
| **Mục đích** | Học tập, demo | Production-ready |
| **Token Economy** | Không ưu tiên | **Ưu tiên hàng đầu** |
| **Cấu trúc** | Đơn giản, linh hoạt | Chuẩn hóa nghiêm ngặt |
| **Quy mô** | 5 skills mẫu | 200+ skills thực tế |
| **Multi-Agent** | Chủ yếu Antigravity | Tất cả AI agents |
| **Versioning** | Không có | Semantic versioning |
| **CLI Tool** | Không có | NPM package đầy đủ |

---

## 🎯 Token Economy - Khái niệm Cốt lõi

### Vấn đề: "The Context Wall"

AI agents có giới hạn về **Context Window** (bộ nhớ ngắn hạn):

```
Cursor:    ~100k tokens
Claude:    ~200k tokens  
Windsurf:  ~32k tokens
GPT-4:     ~8k-128k tokens
```

**Vấn đề**:
- Mỗi skill được load vào context window
- Quá nhiều skills = Hết memory cho code thực tế
- AI "quên" instructions hoặc bị confused

### Giải pháp: High-Density Design

**Mục tiêu**: Tối đa hóa thông tin / token

```
Thông thường: "You should use BLoC for state management." (8 words)
High-Density: "Use BLoC for state management." (5 words)
→ Tiết kiệm 37.5% tokens!
```

---

## 📐 Chuẩn High-Density

### 1. Quy tắc Kích thước Nghiêm ngặt

| Element | Giới hạn | Hành động nếu vượt |
|---------|----------|-------------------|
| **SKILL.md total** | **70 lines** | Extract to references/ |
| Inline code block | 10 lines | Move to references/ |
| Anti-pattern item | 15 words | Compress to imperative |
| Tables | 8 rows | Extract to references/ |
| Explanatory sections | 10 lines | Extract to references/ |

**Ví dụ thực tế**:

```markdown
❌ KHÔNG TỐT (Quá dài - 15 lines):

## Error Handling

When handling errors in your application, it's very important to 
make sure that you properly catch and handle all exceptions. You 
should always use try-catch blocks and make sure to log the errors 
appropriately. It's also a good practice to show user-friendly 
error messages instead of technical stack traces. Remember to 
always clean up resources in finally blocks...

✅ TỐT (High-Density - 5 lines):

## Error Handling

- Use try-catch blocks for all async operations
- Log errors with context (ID, state, timestamp)
- Show user-friendly messages, not stack traces
- Clean up resources in finally blocks
- Use custom exception types for predictable failures
```

### 2. Imperative Compression

**Nguyên tắc**: Bắt đầu bằng động từ, bỏ từ thừa

```markdown
❌ Verbose (Conversational):
"You should really consider using dependency injection because 
it makes your code more testable and maintainable."

✅ Compressed (Imperative):
"Use DI for testability and maintainability."
```

**Kỹ thuật**:
- Bỏ "You should", "Please", "It's important to"
- Bỏ articles ("the", "a", "an") nếu vẫn đọc được
- Dùng abbreviations chuẩn: cfg, param, impl, auth
- Bullet points > Paragraphs (3x density)

### 3. Progressive Disclosure (Ba cấp độ)

```typescript
Level 1: Metadata (Triggers) → AGENTS.md index (Proactive)
Level 2: SKILL.md Body (70 lines) → Core guidelines (When triggered)
Level 3: References/Scripts/Assets → Deep knowledge (On-demand)
```

**Ví dụ cụ thể**:

```
skills/flutter/bloc-state-management/
├── SKILL.md                    # Level 2: Core rules (40-70 lines)
│   - Khi nào dùng BLoC
│   - Cấu trúc cơ bản
│   - Anti-patterns chính
│
├── references/                 # Level 3: Lazy loaded
│   ├── patterns.md            # Detailed patterns
│   ├── examples.md            # Complex examples
│   └── migration.md           # Migration guides
│
└── scripts/                    # Never loaded
    └── generate-bloc.sh       # Code generator
```

**Lợi ích**:
- SKILL.md nhỏ gọn → Load nhanh
- References chỉ load khi cần → Tiết kiệm tokens
- Scripts execute trực tiếp → Không tốn context

---

## 🏗️ Cấu trúc Chuẩn

### Directory Structure

```text
skills/
└── {category}/                     # e.g., "flutter" (lowercase)
    └── {skill-name}/               # e.g., "bloc-state-management" (kebab-case)
        ├── SKILL.md                # Core Logic (High Density, <70 lines)
        ├── scripts/                # Executable code (Deterministic tasks)
        │   └── automation.py
        ├── references/             # Heavy Examples (Lazy loaded)
        │   ├── patterns.md
        │   └── examples.md
        └── assets/                 # Output templates (Never loaded)
            └── template.json
```

### SKILL.md Template

```markdown
---
name: Skill Name
description: 1-sentence purpose (max 100 chars)
metadata:
  labels: [tag1, tag2, tag3]
  triggers:
    files: ['**/*.ext', 'characteristic-file.json']
    keywords: [term1, term2, term3]
---

# Skill Name

## **Priority: P0 (CRITICAL)**

## Structure

```text
expected/
└── file/
    └── layout/
```

## Guidelines

- **Do This**: Imperative instruction
- **Do That**: Another instruction
- **Use X**: For Y scenario

## Anti-Patterns

- **No X**: Do Y instead. [Optional context, max 15 words]
- **No Z**: Use A, not B.

## References

- [Detailed Patterns](references/patterns.md)
- [Examples](references/examples.md)
```

### Frontmatter Metadata

**Quan trọng**: Metadata giúp AI **proactively activate** skills

```yaml
---
name: BLoC State Management
description: Event-driven state management for Flutter apps.
metadata:
  labels: [state, architecture, flutter]
  triggers:
    # File patterns that suggest this skill is relevant
    files: 
      - '**/*_bloc.dart'
      - '**/*_event.dart'
      - '**/*_state.dart'
      - 'pubspec.yaml'  # If contains flutter_bloc
    # Keywords in user requests
    keywords: 
      - bloc
      - state management
      - event
      - emit
---
```

**Cách hoạt động**:
1. CLI tạo file `AGENTS.md` với bảng index
2. AI đọc `AGENTS.md` → Biết skills nào available
3. Khi context match triggers → AI load SKILL.md
4. Nếu cần chi tiết → AI load references/

---

## 🎨 Anti-Pattern Format (Strict)

### Quy tắc nghiêm ngặt

**Format**: `**No X**: Do Y[, not Z]. [Optional context, max 15 words total]`

### Ví dụ so sánh

```markdown
❌ VERBOSE (24 words):
- **No Manual Emit**: Avoid .then() - Do not call emit() inside 
  Future.then; always use await or emit.forEach to ensure proper 
  state emission.

✅ COMPRESSED (11 words):
- **No .then()**: Use `await` or `emit.forEach()` to emit states.

❌ VERBOSE (18 words):
- **No UI Logic**: Logic in Builder - Do not perform calculations 
  or data formatting inside BlocBuilder widget.

✅ COMPRESSED (9 words):
- **No Logic in Builder**: Perform calculations in BLoC, not UI.
```

### Template chuẩn

```markdown
## Anti-Patterns

- **No Magic Numbers**: Use named constants or config.
- **No Deep Nesting**: Use guard clauses and early returns.
- **No Global State**: Use dependency injection or state management.
- **No Empty Catch**: Always handle, log, or rethrow errors.
- **No .then()**: Use `await` for async operations.
```

---

## 🚀 AGENTS.md - Universal Index

### Mục đích

File `AGENTS.md` là **universal entry point** cho tất cả AI agents:

```markdown
<!-- SKILLS_INDEX_START -->
# Agent Skills Index

IMPORTANT: Prefer retrieval-led reasoning. Consult skill files before acting.

| Skill ID | Triggers | Description |
| :--- | :--- | :--- |
| flutter/bloc-state-management | `**/*_bloc.dart,**/*_event.dart,bloc,state,event,emit` | Event-driven state management for Flutter. |
| react/hooks | `**/*.tsx,**/*.jsx,useState,useEffect,useCallback,useMemo` | Modern React patterns with Hooks. |
| common/best-practices | `solid,kiss,dry,yagni,naming` | Universal clean code principles. |

<!-- SKILLS_INDEX_END -->
```

### Lợi ích

1. **Proactive Activation**: AI biết skills nào available mà không cần load tất cả
2. **Multi-Agent Support**: Cursor, Claude, Copilot, Windsurf đều đọc được
3. **Token Efficient**: Chỉ ~50 tokens cho toàn bộ index
4. **Auto-Generated**: CLI tự động update khi sync

---

## 🛠️ CLI Tool

### Cài đặt và Sử dụng

```bash
# Initialize (tạo .skillsrc)
npx agent-skills-standard@latest init

# Sync skills từ registry
npx agent-skills-standard@latest sync

# Validate skill format
npx agent-skills-standard@latest validate

# Report feedback
npx agent-skills-standard@latest feedback

# Upgrade CLI
npx agent-skills-standard@latest upgrade
```

### Configuration (.skillsrc)

```yaml
registry: https://github.com/HoangNguyen0403/agent-skills-standard
agents: [cursor, copilot, antigravity]

skills:
  flutter:
    ref: flutter-v1.2.0
    exclude: ['getx-navigation']  # Không sync skill này
    include:
      - 'bloc-state-management'
      - 'react/hooks'              # Cross-category
      - 'common/*'                 # Tất cả common skills
    custom_overrides: ['bloc-state-management']  # Không overwrite

  common:
    ref: common-v1.4.0
```

### Multi-Agent Mapping

| Agent | Target Path | Integration |
|-------|-------------|-------------|
| **Cursor** | `.cursor/skills/` | Auto via `.cursorrules` |
| **Antigravity** | `.agent/skills/` | Auto discovery |
| **Claude Code** | `.claude/skills/` | Referenced in `CLAUDE.md` |
| **Copilot** | `.github/skills/` | Auto discovery |
| **Windsurf** | `.windsurf/skills/` | Auto discovery |

---

## 📊 Token Calculation

### Built-in Tool

```bash
pnpm calculate-tokens
```

**Output**:
```json
{
  "flutter": {
    "totalTokens": 8780,
    "avgPerSkill": 399,
    "skillCount": 22,
    "largestSkills": [
      {"name": "bloc-state-management", "tokens": 487},
      {"name": "clean-architecture", "tokens": 456}
    ]
  }
}
```

### Mục tiêu

- **Primary SKILL.md**: < 500 tokens
- **Category average**: < 450 tokens/skill
- **Total project**: < 20k tokens (để dành 80k+ cho code)

---

## 🎓 Best Practices cho High-Density Skills

### 1. Viết Imperative

```markdown
❌ "You should consider using..."
✅ "Use..."

❌ "It's important to remember that..."
✅ "Remember:"

❌ "Please make sure to..."
✅ "Ensure..."
```

### 2. Compress Information

```markdown
❌ Verbose:
"When you are working with asynchronous operations, it is very 
important to always use try-catch blocks to handle any potential 
errors that might occur during the execution."

✅ Compressed:
"Use try-catch for async operations to handle errors."
```

### 3. Use Abbreviations

**Chuẩn**:
- cfg → configuration
- param → parameter
- impl → implementation
- auth → authentication
- repo → repository
- util → utility

**Không chuẩn** (tránh):
- u → you
- pls → please
- thx → thanks

### 4. Bullet Points > Paragraphs

```markdown
❌ Paragraph (verbose):
Error handling is crucial. You should use try-catch blocks, 
log errors with context, and show user-friendly messages.

✅ Bullets (3x density):
- Use try-catch blocks
- Log errors with context
- Show user-friendly messages
```

### 5. Progressive Disclosure

**SKILL.md** (Core - Always loaded):
```markdown
## Error Handling

- Use try-catch for async operations
- Log with context (ID, state, timestamp)
- Show user-friendly messages
- Clean up in finally blocks

See [references/error-handling.md](references/error-handling.md) for examples.
```

**references/error-handling.md** (Details - Lazy loaded):
```markdown
# Error Handling Examples

## Example 1: API Call

```dart
try {
  final data = await api.fetchUser(id);
  return Right(data);
} on NetworkException catch (e) {
  logger.error('Network error', extra: {'userId': id, 'error': e});
  return Left(NetworkFailure(message: 'Connection failed'));
} catch (e) {
  logger.error('Unexpected error', extra: {'userId': id, 'error': e});
  return Left(UnknownFailure());
} finally {
  await cleanup();
}
```

## Example 2: ...
```

---

## 🔄 Versioning và Registry

### Semantic Versioning

```yaml
skills:
  flutter:
    ref: flutter-v1.2.0  # Major.Minor.Patch
```

**Quy tắc**:
- **Major** (v2.0.0): Breaking changes
- **Minor** (v1.2.0): New skills, backward compatible
- **Patch** (v1.2.1): Bug fixes, clarifications

### Private Registry

Bạn có thể host registry riêng:

```yaml
# .skillsrc
registry: https://github.com/your-company/skills-registry
```

**Cấu trúc tương tự**:
```
your-skills-registry/
├── skills/
│   ├── company-standards/
│   ├── project-specific/
│   └── ...
└── cli/
```

---

## 📈 So sánh với Antigravity Skills

### Khi nào dùng Antigravity Skills (Basic)

✅ **Phù hợp khi**:
- Học tập, thử nghiệm
- Dự án cá nhân, nhỏ
- Không quan tâm token economy
- Muốn linh hoạt, tự do

### Khi nào dùng Agent Skills Standard (High-Density)

✅ **Phù hợp khi**:
- Dự án production, team
- Cần chuẩn hóa nghiêm ngặt
- Quan tâm performance, cost
- Multi-agent environment
- Cần versioning, sync

### Migration Path

```
1. Bắt đầu: Antigravity Skills (học cơ bản)
   ↓
2. Thực hành: Tạo skills đơn giản
   ↓
3. Nâng cao: Áp dụng High-Density principles
   ↓
4. Production: Migrate to Agent Skills Standard
```

---

## 🎯 Checklist tạo High-Density Skill

### Phase 1: Planning
- [ ] Xác định use case cụ thể
- [ ] Tính token budget (target < 500 tokens)
- [ ] Quyết định Level 2 vs Level 3 content

### Phase 2: Writing
- [ ] Viết frontmatter với triggers rõ ràng
- [ ] Core guidelines trong SKILL.md (< 70 lines)
- [ ] Sử dụng imperative compression
- [ ] Anti-patterns theo strict format

### Phase 3: Optimization
- [ ] Mỗi anti-pattern < 15 words
- [ ] Inline code < 10 lines
- [ ] Tables < 8 rows
- [ ] Extract details to references/

### Phase 4: Validation
- [ ] Run `validate` command
- [ ] Check token count
- [ ] Test với nhiều AI agents
- [ ] Verify proactive activation

---

## 💡 Ví dụ Thực tế

### Before (Verbose - 120 lines, ~800 tokens)

```markdown
# BLoC State Management

## Introduction

BLoC (Business Logic Component) is a design pattern that helps 
you separate business logic from UI. It's very important to 
understand how to use it properly...

[100+ lines of verbose explanations]
```

### After (High-Density - 55 lines, ~380 tokens)

```markdown
---
name: BLoC State Management
description: Event-driven state management for Flutter apps.
metadata:
  labels: [state, architecture, flutter]
  triggers:
    files: ['**/*_bloc.dart', '**/*_event.dart']
    keywords: [bloc, state, event, emit]
---

# BLoC State Management

## **Priority: P0 (CRITICAL)**

## Structure

```text
lib/
└── features/
    └── auth/
        ├── bloc/
        │   ├── auth_bloc.dart
        │   ├── auth_event.dart
        │   └── auth_state.dart
        └── ui/
```

## Guidelines

- **Event-Driven**: UI dispatches events, BLoC emits states
- **Single Responsibility**: One BLoC per feature
- **Immutable States**: Use sealed classes or freezed
- **Error Handling**: Emit error states, don't throw

## Anti-Patterns

- **No .then()**: Use `await` or `emit.forEach()` to emit states.
- **No Logic in Builder**: Perform calculations in BLoC, not UI.
- **No Mutable State**: Use immutable state classes.

## References

- [Patterns](references/patterns.md)
- [Examples](references/examples.md)
```

**Kết quả**: Giảm 52% tokens, tăng clarity!

---

## 🚀 Kết luận

**High-Density Skills** là evolution của Agentic Skills:

1. **Token Economy First**: Mỗi word đều có giá trị
2. **Progressive Disclosure**: Load đúng lúc, đúng chỗ
3. **Imperative Compression**: Ngắn gọn, súc tích
4. **Production-Ready**: Versioning, CLI, multi-agent

**Lộ trình học tập**:
1. ✅ Hiểu Agentic Skills cơ bản (docs 01-06)
2. ✅ Đọc High-Density Skills (doc này)
3. ✅ Thực hành compress existing skills
4. ✅ Áp dụng vào production projects

---

**Tài liệu tham khảo**:
- Repository: https://github.com/HoangNguyen0403/agent-skills-standard
- NPM Package: https://www.npmjs.com/package/agent-skills-standard
