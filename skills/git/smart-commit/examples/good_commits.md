# Good Commit Message Examples

This file contains **golden examples** of excellent commit messages that follow best practices.

---

## ✅ Example 1: Simple Feature Addition

```
feat(auth): add password reset functionality
```

**Why it's good:**
- Clear type: `feat` (new feature)
- Specific scope: `auth`
- Imperative mood: "add" not "added"
- Concise and descriptive
- Under 72 characters

---

## ✅ Example 2: Bug Fix

```
fix(api): resolve null pointer in user endpoint
```

**Why it's good:**
- Correct type: `fix`
- Identifies location: `api`
- Describes the problem: "null pointer"
- Specifies where: "user endpoint"

---

## ✅ Example 3: Documentation Update

```
docs(readme): update installation instructions
```

**Why it's good:**
- Appropriate type: `docs`
- Clear scope: `readme`
- Describes what changed: "installation instructions"

---

## ✅ Example 4: Feature with Body

```
feat(database): add connection pooling

Implement connection pooling to improve performance under high load.
Pool size is configurable via DB_POOL_SIZE environment variable.

This reduces connection overhead by 60% in benchmarks.
```

**Why it's good:**
- Clear subject line
- Blank line separating subject from body
- Body explains WHY and WHAT
- Includes performance metrics
- Mentions configuration

---

## ✅ Example 5: Breaking Change

```
feat(api)!: redesign authentication endpoints

BREAKING CHANGE: The /auth endpoint now requires OAuth2 instead of
basic authentication. All clients must update to use the new OAuth2 flow.

Migration guide: See docs/migration/v2-auth.md for step-by-step
instructions on updating your client code.
```

**Why it's good:**
- Breaking change indicator: `!` after scope
- BREAKING CHANGE footer clearly explains impact
- Provides migration path
- Links to documentation

---

## ✅ Example 6: Performance Improvement

```
perf(search): optimize query performance with indexes

Add database indexes on frequently queried fields (user_id, created_at).
This reduces average query time from 450ms to 12ms.
```

**Why it's good:**
- Correct type: `perf`
- Specific improvement described
- Quantified results (450ms → 12ms)
- Explains how it was achieved

---

## ✅ Example 7: Refactoring

```
refactor(utils): extract validation logic into separate module
```

**Why it's good:**
- Type: `refactor` (no functionality change)
- Clear scope: `utils`
- Describes the refactoring action

---

## ✅ Example 8: Test Addition

```
test(auth): add integration tests for login flow
```

**Why it's good:**
- Type: `test`
- Scope indicates what's being tested
- Describes test coverage added

---

## ✅ Example 9: Build System Change

```
build(deps): upgrade react from 17.0.2 to 18.2.0
```

**Why it's good:**
- Type: `build` (dependency change)
- Scope: `deps`
- Specific version numbers
- Clear what was upgraded

---

## ✅ Example 10: CI/CD Update

```
ci(github): add automated security scanning workflow
```

**Why it's good:**
- Type: `ci`
- Platform specified: `github`
- Describes new automation

---

## ✅ Example 11: Multiple Scopes (Related Changes)

```
feat(api,ui): add user profile editing

- API: Add PUT /users/:id endpoint
- UI: Add profile edit form with validation
- Both components tested and documented
```

**Why it's good:**
- Multiple scopes clearly indicated
- Body breaks down changes by component
- Mentions testing and documentation

---

## ✅ Example 12: Style/Formatting

```
style(components): format code with prettier
```

**Why it's good:**
- Type: `style` (no logic change)
- Scope: `components`
- Tool mentioned: `prettier`

---

## 🎯 Key Takeaways

1. **Be specific**: "add login" > "update auth"
2. **Use imperative mood**: "add" not "added"
3. **Keep subject under 72 chars**
4. **Use body for complex changes**
5. **Include metrics when relevant**
6. **Always indicate breaking changes**
7. **Reference issues/PRs when applicable**

---

## 📚 More Examples by Type

### feat (Features)
```
feat(payment): integrate stripe payment gateway
feat(ui): add dark mode toggle
feat(export): support CSV export format
```

### fix (Bug Fixes)
```
fix(login): prevent duplicate session creation
fix(validation): handle empty email input
fix(memory): resolve memory leak in websocket
```

### docs (Documentation)
```
docs(api): add swagger documentation
docs(contributing): update code review guidelines
docs: fix typo in installation guide
```

### refactor (Code Refactoring)
```
refactor(auth): simplify token validation logic
refactor(database): migrate to repository pattern
refactor: extract common utilities to shared module
```

### perf (Performance)
```
perf(images): implement lazy loading
perf(api): add response caching
perf(bundle): reduce bundle size by 40%
```

### test (Tests)
```
test(api): add e2e tests for checkout flow
test(utils): increase coverage to 95%
test: add missing unit tests for validators
```

---

**Remember**: These are templates, not rigid rules. Adapt to your project's needs while maintaining clarity and consistency!
