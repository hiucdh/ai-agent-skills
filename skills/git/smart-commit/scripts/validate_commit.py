#!/usr/bin/env python3
"""
Smart Commit Validation Script

Validates git commit messages against Conventional Commits specification.
Exit codes: 0 (valid), 1 (invalid)

Usage:
    python validate_commit.py "feat(auth): add login feature"
"""

import sys
import re


# Valid commit types
VALID_TYPES = {
    'feat', 'fix', 'docs', 'style', 'refactor',
    'perf', 'test', 'build', 'ci', 'chore'
}

# Maximum subject line length
MAX_SUBJECT_LENGTH = 72

# Words that indicate past tense (should use imperative)
PAST_TENSE_INDICATORS = ['added', 'fixed', 'updated', 'changed', 'removed', 'deleted']


def validate_commit_message(message: str) -> tuple[bool, list[str]]:
    """
    Validate a commit message.
    
    Args:
        message: The commit message to validate
        
    Returns:
        Tuple of (is_valid, error_messages)
    """
    errors = []
    
    # Split into lines
    lines = message.strip().split('\n')
    if not lines:
        errors.append("❌ Commit message is empty")
        return False, errors
    
    subject = lines[0]
    
    # Check 1: Conventional Commits format
    # Pattern: type(scope): description OR type: description OR type(scope)!: description
    pattern = r'^(feat|fix|docs|style|refactor|perf|test|build|ci|chore)(\([a-z0-9\-]+\))?(!)?:\s.+'
    if not re.match(pattern, subject):
        errors.append(
            "❌ Subject line must follow format: type(scope): description\n"
            f"   Examples: 'feat(auth): add login', 'fix: resolve bug'\n"
            f"   Got: '{subject}'"
        )
        return False, errors
    
    # Extract components
    match = re.match(r'^([a-z]+)(\([a-z0-9\-]+\))?(!)?:\s(.+)$', subject)
    if not match:
        errors.append(f"❌ Failed to parse commit message: '{subject}'")
        return False, errors
    
    commit_type = match.group(1)
    scope = match.group(2)
    breaking = match.group(3)
    description = match.group(4)
    
    # Check 2: Valid type
    if commit_type not in VALID_TYPES:
        errors.append(
            f"❌ Invalid commit type: '{commit_type}'\n"
            f"   Valid types: {', '.join(sorted(VALID_TYPES))}"
        )
    
    # Check 3: Subject length
    if len(subject) > MAX_SUBJECT_LENGTH:
        errors.append(
            f"❌ Subject line too long: {len(subject)} chars (max {MAX_SUBJECT_LENGTH})\n"
            f"   Subject: '{subject}'"
        )
    
    # Check 4: Description should not be empty
    if not description.strip():
        errors.append("❌ Description cannot be empty")
    
    # Check 5: Description should start with lowercase (unless proper noun)
    if description and description[0].isupper() and not description.split()[0] in ['API', 'UI', 'HTTP', 'URL', 'JSON', 'XML', 'SQL', 'CSS', 'HTML']:
        errors.append(
            f"❌ Description should start with lowercase\n"
            f"   Got: '{description}'\n"
            f"   Suggestion: '{description[0].lower() + description[1:]}'"
        )
    
    # Check 6: Description should not end with period
    if description.endswith('.'):
        errors.append(
            f"❌ Description should not end with period\n"
            f"   Got: '{description}'\n"
            f"   Suggestion: '{description[:-1]}'"
        )
    
    # Check 7: Check for past tense (should use imperative mood)
    first_word = description.split()[0].lower() if description else ''
    if first_word in PAST_TENSE_INDICATORS:
        imperative = first_word[:-1] if first_word.endswith('d') else first_word[:-2]
        errors.append(
            f"❌ Use imperative mood, not past tense\n"
            f"   Got: '{first_word}'\n"
            f"   Suggestion: '{imperative}'"
        )
    
    # Check 8: Generic/vague descriptions
    generic_terms = ['update', 'fix', 'change', 'misc', 'stuff', 'things', 'wip']
    if description.lower().strip() in generic_terms:
        errors.append(
            f"❌ Description too generic: '{description}'\n"
            f"   Be specific about what was changed"
        )
    
    # Check 9: Breaking change validation
    if breaking:
        # Check if BREAKING CHANGE footer exists
        has_breaking_footer = any('BREAKING CHANGE:' in line for line in lines)
        if not has_breaking_footer:
            errors.append(
                "❌ Breaking change indicator (!) requires BREAKING CHANGE: footer\n"
                "   Add a footer explaining the breaking change"
            )
    
    # Check 10: Body formatting (if present)
    if len(lines) > 1:
        # Second line should be blank
        if lines[1].strip() != '':
            errors.append(
                "❌ Second line must be blank (separating subject from body)\n"
                f"   Got: '{lines[1]}'"
            )
        
        # Check body line lengths
        for i, line in enumerate(lines[2:], start=3):
            if len(line) > MAX_SUBJECT_LENGTH and not line.startswith('BREAKING CHANGE:'):
                errors.append(
                    f"❌ Line {i} too long: {len(line)} chars (max {MAX_SUBJECT_LENGTH})\n"
                    f"   Line: '{line[:50]}...'"
                )
    
    return len(errors) == 0, errors


def main():
    """Main entry point."""
    if len(sys.argv) != 2:
        print("Usage: python validate_commit.py \"<commit_message>\"")
        print("\nExample:")
        print('  python validate_commit.py "feat(auth): add login feature"')
        sys.exit(1)
    
    message = sys.argv[1]
    
    is_valid, errors = validate_commit_message(message)
    
    if is_valid:
        print("✅ Commit message is valid!")
        print(f"\nMessage: {message.split(chr(10))[0]}")
        sys.exit(0)
    else:
        print("❌ Commit message validation failed!\n")
        for error in errors:
            print(error)
        print("\n" + "="*60)
        print("📚 Conventional Commits Format:")
        print("   type(scope): description")
        print("\n   Valid types: feat, fix, docs, style, refactor,")
        print("                perf, test, build, ci, chore")
        print("\n   Example: feat(auth): add password reset functionality")
        print("="*60)
        sys.exit(1)


if __name__ == '__main__':
    main()
