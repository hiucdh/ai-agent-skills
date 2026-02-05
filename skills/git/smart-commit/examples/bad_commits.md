# Bad Commit Message Examples (Anti-Patterns)

This file contains examples of **poor commit messages** to avoid, with explanations of why they're problematic.

---

## ❌ Example 1: Too Vague

```
fix bug
```

**Why it's bad:**
- No scope specified
- "bug" is too generic - which bug?
- No description of what was fixed
- Doesn't help future developers understand the change

**Better version:**
```
fix(auth): resolve session timeout on mobile browsers
```

---

## ❌ Example 2: Past Tense

```
feat(api): added new endpoint
```

**Why it's bad:**
- Uses past tense "added" instead of imperative "add"
- Conventional Commits requires imperative mood

**Better version:**
```
feat(api): add user profile endpoint
```

---

## ❌ Example 3: Too Long Subject

```
feat(auth): add a new authentication system that supports OAuth2, SAML, and basic auth with password reset functionality and email verification
```

**Why it's bad:**
- Subject line is 134 characters (max should be 72)
- Tries to describe too much in subject
- Hard to read in git log

**Better version:**
```
feat(auth): add multi-provider authentication support

Implement OAuth2, SAML, and basic auth providers with unified interface.
Includes password reset and email verification features.
```

---

## ❌ Example 4: No Type

```
update user service
```

**Why it's bad:**
- Missing commit type (feat, fix, etc.)
- Not following Conventional Commits format
- "update" is vague

**Better version:**
```
refactor(user): simplify user service validation logic
```

---

## ❌ Example 5: Wrong Type

```
feat(api): fix broken endpoint
```

**Why it's bad:**
- Type is `feat` but it's actually a fix
- Misleading for changelog generation
- Confuses semantic versioning

**Better version:**
```
fix(api): resolve 500 error in user endpoint
```

---

## ❌ Example 6: Generic "WIP"

```
wip
```

**Why it's bad:**
- "Work in progress" commits should not be pushed
- No information about what's being worked on
- Pollutes git history

**Better approach:**
- Use feature branches
- Squash WIP commits before merging
- Or at minimum: `wip(feature): add initial user model structure`

---

## ❌ Example 7: Capitalized Description

```
feat(auth): Add Login Feature
```

**Why it's bad:**
- Description should start with lowercase
- Looks like a title, not a commit message

**Better version:**
```
feat(auth): add login feature
```

---

## ❌ Example 8: Ends with Period

```
fix(api): resolve null pointer error.
```

**Why it's bad:**
- Subject line should not end with period
- Conventional Commits style guideline

**Better version:**
```
fix(api): resolve null pointer error
```

---

## ❌ Example 9: Multiple Unrelated Changes

```
feat(api): add user endpoint and fix database bug and update docs
```

**Why it's bad:**
- Mixing multiple types (feat + fix + docs)
- Should be separate commits
- Hard to revert if needed

**Better approach:**
Split into 3 commits:
```
feat(api): add user profile endpoint
fix(database): resolve connection pool leak
docs(api): update endpoint documentation
```

---

## ❌ Example 10: No Description

```
feat(auth):
```

**Why it's bad:**
- Missing description entirely
- Provides no information about the change

**Better version:**
```
feat(auth): add two-factor authentication
```

---

## ❌ Example 11: Breaking Change Without Footer

```
feat(api)!: change authentication flow
```

**Why it's bad:**
- Has breaking change indicator `!` but no BREAKING CHANGE footer
- Doesn't explain what breaks or how to migrate

**Better version:**
```
feat(api)!: change authentication flow

BREAKING CHANGE: Authentication now requires OAuth2 tokens instead of
API keys. Update client code to use OAuth2 flow.
See docs/migration.md for details.
```

---

## ❌ Example 12: Emoji Overload

```
✨🎉 feat(ui): add 🚀 new feature 💯
```

**Why it's bad:**
- Emojis are not part of Conventional Commits
- Reduces readability
- Inconsistent across team

**Better version:**
```
feat(ui): add user dashboard with analytics
```

---

## ❌ Example 13: All Caps

```
FIX(API): RESOLVE BUG
```

**Why it's bad:**
- Shouting in commit messages
- Hard to read
- Not following convention

**Better version:**
```
fix(api): resolve timeout in search endpoint
```

---

## ❌ Example 14: Commit Message as Code Comment

```
feat(api): // TODO: finish this later
```

**Why it's bad:**
- Commit message is not a code comment
- Indicates incomplete work
- Should not be committed

**Better approach:**
- Finish the work before committing
- Or use proper WIP workflow

---

## ❌ Example 15: Passive Voice

```
fix(auth): bug was fixed in login
```

**Why it's bad:**
- Passive voice ("was fixed")
- Should use imperative mood

**Better version:**
```
fix(auth): resolve login validation error
```

---

## 🚫 Common Anti-Patterns Summary

| Anti-Pattern | Example | Issue |
|--------------|---------|-------|
| Too vague | "update" | No context |
| Past tense | "added" | Wrong mood |
| Too long | 100+ chars | Unreadable |
| No type | "update user" | Missing format |
| Wrong type | feat for fix | Misleading |
| WIP commits | "wip" | Incomplete |
| Capitalized | "Add Feature" | Wrong style |
| Period at end | "fix bug." | Style issue |
| Multiple changes | "feat+fix+docs" | Should split |
| No description | "feat(api):" | No info |
| Missing footer | "!: change" | Incomplete |
| Emojis | "✨ feat" | Non-standard |

---

## 💡 Quick Fixes

**If your commit message:**
- Is vague → Add specific details
- Uses past tense → Change to imperative
- Is too long → Move details to body
- Has no type → Add feat/fix/docs/etc.
- Has wrong type → Use correct type
- Is WIP → Finish work or use feature branch
- Is capitalized → Use lowercase
- Ends with period → Remove it
- Mixes changes → Split into multiple commits
- Has no description → Describe the change
- Has breaking change → Add BREAKING CHANGE footer
- Has emojis → Remove them

---

**Remember**: Good commit messages are documentation for your future self and your team!
