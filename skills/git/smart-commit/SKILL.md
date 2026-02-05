---
name: smart-commit
version: 2.0.0
description: Intelligently generates and validates git commit messages following Conventional Commits specification. Use when user asks to commit, save changes, write commit message, or push to git.
metadata:
  level: 5
  labels: [git, automation, validation, conventional-commits]
  triggers:
    keywords: [commit, save work, git push, write commit, commit changes, save to git]
---

# Smart Commit - Level 5 Skill

Professional-grade git commit message generation with automatic validation, change analysis, and quality assurance.

## **Priority: P0 (CRITICAL)**

You MUST follow these instructions exactly when the user requests a git commit.

---

## Workflow Overview

```
1. Analyze Changes → 2. Generate Message → 3. Validate → 4. Commit
```

---

## Instructions

### Step 1: Analyze Changes

**MUST run the analysis script first:**

```bash
python scripts/analyze_changes.py
```

This script will:
- Parse `git diff` and `git status`
- Identify changed files and their types
- Suggest appropriate commit type (feat, fix, docs, etc.)
- Detect potential breaking changes
- Output structured analysis for you to use

**If the script is not available**, manually analyze:
- Run `git status` to see staged changes
- Run `git diff --staged` to see actual changes
- Identify the primary purpose of changes

### Step 2: Generate Commit Message

Based on the analysis, generate a commit message following **Conventional Commits** format:

#### Format:
```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

#### Valid Types:
- **feat**: A new feature
- **fix**: A bug fix
- **docs**: Documentation only changes
- **style**: Code style changes (formatting, missing semicolons, etc.)
- **refactor**: Code change that neither fixes a bug nor adds a feature
- **perf**: Performance improvements
- **test**: Adding or updating tests
- **build**: Changes to build system or dependencies
- **ci**: Changes to CI configuration
- **chore**: Other changes that don't modify src or test files

#### Rules:
1. **Subject line** (first line):
   - MUST be lowercase (except proper nouns)
   - MUST be imperative mood ("add feature" not "added feature")
   - MUST be max 72 characters
   - MUST NOT end with a period
   - Format: `type(scope): description`

2. **Scope** (optional but recommended):
   - Use component/module name
   - Examples: `auth`, `api`, `ui`, `database`

3. **Body** (optional):
   - Separate from subject with blank line
   - Explain WHAT and WHY, not HOW
   - Wrap at 72 characters

4. **Footer** (for breaking changes):
   - Start with `BREAKING CHANGE: `
   - Describe the breaking change and migration path

#### Examples Reference:
**MUST review** the golden examples before generating:
```markdown
# Read good examples
view_file("examples/good_commits.md")

# Read anti-patterns to avoid
view_file("examples/bad_commits.md")
```

### Step 3: Validate Message

**CRITICAL: You MUST validate the commit message using the validation script.**

```bash
python scripts/validate_commit.py "<commit_message>"
```

**Validation checks:**
- ✅ Conventional Commits format
- ✅ Valid commit type
- ✅ Subject length (max 72 chars)
- ✅ Lowercase subject (except proper nouns)
- ✅ Imperative mood
- ✅ No period at end
- ✅ Breaking change notation

**Exit codes:**
- `0`: Message is valid → Proceed to commit
- `1`: Message is invalid → Fix based on error output and re-validate

**If validation fails:**
1. Read the error messages from script output
2. Fix the commit message
3. Re-run validation
4. Repeat until validation passes

### Step 4: Commit Changes

Once validation passes (exit code 0):

```bash
git commit -m "<validated_message>"
```

**For multi-line commits:**
```bash
git commit -m "<subject>" -m "<body>" -m "<footer>"
```

---

## Anti-Patterns (FORBIDDEN)

❌ **DO NOT** use generic messages:
- "fix bug"
- "update"
- "changes"
- "wip"
- "misc"

❌ **DO NOT** skip validation script

❌ **DO NOT** mix multiple types in one commit

❌ **DO NOT** exceed 72 characters in subject

❌ **DO NOT** use past tense ("added", "fixed")

❌ **DO NOT** capitalize subject line (except proper nouns)

---

## Configuration

You MAY read the configuration file for customization:

```bash
view_file("resources/commit_types.yaml")
```

This contains detailed descriptions of when to use each commit type.

---

## Advanced Features

### Breaking Changes

If changes break backward compatibility:

```
feat(api)!: redesign authentication flow

BREAKING CHANGE: The /auth endpoint now requires OAuth2.
Migration: Update client code to use new OAuth2 flow.
See docs/migration.md for details.
```

Note the `!` after scope to indicate breaking change.

### Multi-paragraph Body

For complex changes:

```
feat(database): add connection pooling

Implement connection pooling to improve database performance
under high load. Pool size is configurable via environment
variable DB_POOL_SIZE (default: 10).

This reduces connection overhead by 60% in benchmarks.
```

---

## Resources

- **Examples**: `examples/good_commits.md` and `examples/bad_commits.md`
- **Config**: `resources/commit_types.yaml`
- **Templates**: `resources/templates.txt`

---

## Troubleshooting

**Q: Validation script fails to run?**
- Check Python is installed: `python --version`
- Check script exists: `ls scripts/validate_commit.py`

**Q: Not sure which commit type to use?**
- Run analysis script: `python scripts/analyze_changes.py`
- Read `resources/commit_types.yaml`
- Check examples in `examples/good_commits.md`

**Q: Changes span multiple types?**
- Split into multiple commits
- Use the primary type for the main change

---

## Example Workflow

```
User: "commit these changes"

You:
1. Run: python scripts/analyze_changes.py
   Output: "Detected: 3 Python files modified, suggests type: feat"

2. Generate message:
   "feat(auth): add password reset functionality"

3. Validate:
   python scripts/validate_commit.py "feat(auth): add password reset functionality"
   Exit code: 0 ✅

4. Commit:
   git commit -m "feat(auth): add password reset functionality"

5. Confirm to user: "✅ Committed with message: feat(auth): add password reset functionality"
```

---

**Remember**: Quality commit messages are documentation. Take time to craft them well!
