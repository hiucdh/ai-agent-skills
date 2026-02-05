# Smart Commit - Level 5 Agentic Skill

Professional-grade git commit message generation with automatic validation, change analysis, and quality assurance.

## 🎯 What It Does

This skill helps AI agents generate high-quality git commit messages that:
- ✅ Follow Conventional Commits specification
- ✅ Are automatically validated for correctness
- ✅ Analyze code changes intelligently
- ✅ Suggest appropriate commit types and scopes
- ✅ Prevent common mistakes and anti-patterns

## 🏗️ Architecture (Level 5)

This is a **Level 5 (Composition)** skill that combines:

1. **SKILL.md**: Comprehensive instructions for AI
2. **Scripts**: Python tools for validation and analysis
3. **Examples**: Golden examples and anti-patterns
4. **Resources**: Templates and configuration

```
smart-commit/
├── SKILL.md                      # Main skill instructions
├── README.md                     # This file
├── scripts/
│   ├── validate_commit.py       # Validates commit messages
│   └── analyze_changes.py       # Analyzes git changes
├── examples/
│   ├── good_commits.md          # Golden examples
│   └── bad_commits.md           # Anti-patterns to avoid
└── resources/
    ├── commit_types.yaml        # Commit type reference
    └── templates.txt            # Message templates
```

## 📦 Installation

### Local (Workspace)
```bash
# Copy to your project
cp -r smart-commit /path/to/your/project/.agent/skills/

# Or create symlink
ln -s /path/to/smart-commit /path/to/your/project/.agent/skills/smart-commit
```

### Global (All Projects)
```bash
# Copy to global skills directory
cp -r smart-commit ~/.gemini/antigravity/skills/

# Or create symlink
ln -s /path/to/smart-commit ~/.gemini/antigravity/skills/smart-commit
```

### Verify Installation
Restart your Antigravity IDE session, then ask:
```
"commit these changes"
```

The AI should automatically use this skill.

## 🚀 Usage

### Basic Usage

Simply ask the AI to commit your changes:

```
"commit these changes"
"save my work to git"
"write a commit message for this"
"commit with a good message"
```

### What Happens Behind the Scenes

1. **Analysis**: AI runs `analyze_changes.py` to understand your changes
2. **Generation**: AI creates a commit message following Conventional Commits
3. **Validation**: AI runs `validate_commit.py` to ensure quality
4. **Commit**: If valid, AI commits with the generated message

### Example Workflow

```
You: "commit these changes"

AI:
1. Analyzing changes...
   → Detected: 3 Python files modified
   → Suggested type: feat
   → Suggested scope: auth

2. Generated message:
   "feat(auth): add password reset functionality"

3. Validating...
   ✅ Commit message is valid!

4. Committing...
   git commit -m "feat(auth): add password reset functionality"

Done! ✅
```

## 🔧 Manual Script Usage

You can also use the scripts directly:

### Validate a Commit Message
```bash
python scripts/validate_commit.py "feat(auth): add login feature"
```

**Output:**
```
✅ Commit message is valid!
Message: feat(auth): add login feature
```

### Analyze Git Changes
```bash
# Stage your changes first
git add .

# Run analysis
python scripts/analyze_changes.py
```

**Output:**
```
🔍 Analyzing Git Changes...

📁 Staged files (3):
   • src/auth/login.py
   • src/auth/validators.py
   • tests/test_auth.py

📊 File Categories:
   • source: 2 file(s)
   • test: 1 file(s)

💡 Suggested Commit Type: feat
   Reason: New code additions detected (2 new definitions)

🎯 Suggested Scope: auth

📝 Example Commit Message:
   feat(auth): describe your changes here
```

## 📚 Features

### 1. Intelligent Change Analysis
- Parses `git diff` and `git status`
- Categorizes files (source, test, docs, config, etc.)
- Suggests appropriate commit type
- Detects breaking changes
- Recommends scope based on changed files

### 2. Comprehensive Validation
Validates 10 aspects of commit messages:
- ✅ Conventional Commits format
- ✅ Valid commit type
- ✅ Subject length (max 72 chars)
- ✅ Lowercase description
- ✅ Imperative mood (not past tense)
- ✅ No period at end
- ✅ No generic terms
- ✅ Breaking change notation
- ✅ Body formatting
- ✅ Line length limits

### 3. Golden Examples
- 12+ examples of excellent commits
- 15+ anti-patterns to avoid
- Organized by commit type
- Explanations of why each is good/bad

### 4. Rich Resources
- Detailed commit type reference
- Decision tree for choosing types
- 8 message templates for different scenarios
- Scope guidelines

## 🎓 Commit Types Reference

| Type | Purpose | Example |
|------|---------|---------|
| **feat** | New feature | `feat(auth): add login` |
| **fix** | Bug fix | `fix(api): resolve timeout` |
| **docs** | Documentation | `docs: update readme` |
| **style** | Formatting | `style: format code` |
| **refactor** | Code restructure | `refactor: simplify logic` |
| **perf** | Performance | `perf: optimize query` |
| **test** | Tests | `test: add unit tests` |
| **build** | Build system | `build: update deps` |
| **ci** | CI/CD | `ci: add workflow` |
| **chore** | Maintenance | `chore: update config` |

## 🔍 Troubleshooting

### Skill Not Activating

**Problem**: AI doesn't use the skill when you ask to commit.

**Solutions:**
1. Check skill is installed: `ls .agent/skills/smart-commit/`
2. Restart Antigravity IDE session
3. Be more explicit: "use smart commit skill to commit these changes"
4. Check SKILL.md exists and has proper frontmatter

### Validation Script Fails

**Problem**: `python scripts/validate_commit.py` fails.

**Solutions:**
1. Check Python is installed: `python --version` (need 3.10+)
2. Check script exists: `ls scripts/validate_commit.py`
3. Check script is executable: `chmod +x scripts/validate_commit.py`

### Analysis Script Shows No Changes

**Problem**: `analyze_changes.py` says no changes detected.

**Solutions:**
1. Stage your changes first: `git add .`
2. Check you're in a git repository: `git status`
3. Ensure you have uncommitted changes

## 🎯 Best Practices

1. **Stage changes before asking AI to commit**
   ```bash
   git add .
   # Then ask AI to commit
   ```

2. **Be specific about scope if AI suggests wrong one**
   ```
   "commit these auth changes with scope 'login'"
   ```

3. **Review the generated message before confirming**
   - AI will show you the message before committing
   - You can ask for changes if needed

4. **Use breaking change notation when appropriate**
   ```
   "commit this breaking change to the API"
   ```

## 📖 Learn More

- **Conventional Commits**: https://www.conventionalcommits.org/
- **Semantic Versioning**: https://semver.org/
- **Examples**: See `examples/good_commits.md`
- **Templates**: See `resources/templates.txt`

## 🤝 Contributing

To improve this skill:

1. Add more examples to `examples/`
2. Enhance validation rules in `scripts/validate_commit.py`
3. Improve analysis logic in `scripts/analyze_changes.py`
4. Update documentation

## 📄 License

MIT License - feel free to use and modify!

## 🎉 Credits

Created as a Level 5 demonstration of Agentic Skills for Google Antigravity IDE.

---

**Happy Committing! 🚀**
