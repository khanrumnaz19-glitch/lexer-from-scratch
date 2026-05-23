# ============================================================
#  Simple Lexer — Calculator Language
#  Just run this file and type any expression!
# ============================================================

import re

# ── Token definitions ────────────────────────────────────────
# Each entry is: (TOKEN_NAME, regex_pattern)
# ORDER MATTERS: more specific patterns must come first!

TOKEN_PATTERNS = [
    ('FLOAT',      r'[0-9]+\.[0-9]+'),              # e.g. 3.14  (before INTEGER so 3.14 isn't split)
    ('INTEGER',    r'[0-9]+'),                       # e.g. 42
    ('KEYWORD',    r'\b(if|while|let|return)\b'),   # reserved words (before IDENTIFIER)
    ('IDENTIFIER', r'[a-zA-Z_][a-zA-Z0-9_]*'),     # e.g. x, myVar, result
    ('OPERATOR',   r'==|!=|<=|>=|[+\-*/=<>]'),     # ==, !=, <=, >= must come before = < >
    ('LPAREN',     r'\('),                           # (
    ('RPAREN',     r'\)'),                           # )
    ('SEMICOLON',  r';'),                            # ;
    ('WHITESPACE', r'[ \t\n]+'),                     # spaces/tabs — will be skipped
    ('ERROR',      r'.'),                            # anything else = error token
]

# Combine all patterns into one big master regex
master_pattern = re.compile(
    '|'.join(f'(?P<{name}>{pattern})' for name, pattern in TOKEN_PATTERNS)
)

# ── The Lexer Function ────────────────────────────────────────
def lexer(source_code):
    """
    Takes a string of source code.
    Returns a list of (TOKEN_TYPE, value) pairs.
    """
    tokens = []

    for match in master_pattern.finditer(source_code):
        token_type  = match.lastgroup   # which pattern matched?
        token_value = match.group()     # what text was matched?

        if token_type == 'WHITESPACE':
            continue   # skip spaces silently

        tokens.append((token_type, token_value))

    return tokens

# ── Pretty Print Helper ───────────────────────────────────────
def print_tokens(source_code, tokens):
    print()
    print(f"  Input : {source_code!r}")
    print(f"  {'TOKEN TYPE':<14} {'VALUE'}")
    print(f"  {'-'*14} {'-'*20}")
    if tokens:
        for ttype, tval in tokens:
            print(f"  {ttype:<14} {tval!r}")
    else:
        print("  (empty input — no tokens)")
    print()

# ── Main Program ──────────────────────────────────────────────
def main():
    print("=" * 50)
    print("       SIMPLE LEXER — Calculator Language")
    print("=" * 50)
    print()
    print("Token types recognised:")
    print("  INTEGER    → whole numbers       e.g. 42")
    print("  FLOAT      → decimal numbers     e.g. 3.14")
    print("  IDENTIFIER → variable names      e.g. x, myVar")
    print("  KEYWORD    → reserved words      e.g. if, while, let, return")
    print("  OPERATOR   → math / comparison   e.g. + - * / = == != <= >=")
    print("  LPAREN     → opening bracket     (")
    print("  RPAREN     → closing bracket     )")
    print("  SEMICOLON  → statement end       ;")
    print("  ERROR      → unrecognised char   e.g. @, #, $")
    print()
    print("Type an expression and press Enter.")
    print("Type 'demo' to see 10 built-in test cases.")
    print("Type 'quit' to exit.")
    print("-" * 50)

    while True:
        try:
            user_input = input("\n>>> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if user_input.lower() == 'quit':
            print("Goodbye!")
            break

        if user_input.lower() == 'demo':
            run_demo()
            continue

        if user_input == '':
            tokens = lexer(user_input)
            print_tokens(user_input, tokens)
            continue

        tokens = lexer(user_input)
        print_tokens(user_input, tokens)

# ── Demo: 10 Test Cases ───────────────────────────────────────
def run_demo():
    test_cases = [
        # (description, input)
        ("Basic variable assignment",     "x = 42"),
        ("Float assignment",              "pi = 3.14"),
        ("Arithmetic expression",         "result = x + y * 2"),
        ("Keyword usage",                 "let total = 0"),
        ("Comparison with parentheses",   "if (x == 10)"),
        ("Multiple operators",            "a = b + c - d / e"),
        ("Chained comparisons",           "x >= 5"),
        ("Semicolon terminator",          "x = 1; y = 2;"),
        ("Error tokens (bad chars)",      "x = @#$"),
        ("Empty / whitespace only",       "   "),
    ]

    print()
    print("=" * 50)
    print("  DEMO — 10 Test Cases")
    print("=" * 50)

    for i, (desc, code) in enumerate(test_cases, 1):
        print(f"\n[Test {i}] {desc}")
        tokens = lexer(code)
        print_tokens(code, tokens)

    print("=" * 50)
    print("  End of demo")
    print("=" * 50)

# ── Entry Point ───────────────────────────────────────────────
if __name__ == "__main__":
    main()
