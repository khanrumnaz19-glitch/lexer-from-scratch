# 🔤 Lexer from Scratch — Using Deterministic Finite Automata (DFA)


> A fully working lexer (tokenizer) built from scratch in Python using Deterministic Finite Automata (DFA) theory — designed for a custom **Calculator Language**.

---

## 📌 Overview

Every compiler or interpreter begins with **lexical analysis** — reading raw source code and grouping characters into meaningful units called **tokens**. This project implements a complete lexer from scratch, covering:

- Designing a custom language specification
- Writing regular expressions for each token type
- Constructing DFA diagrams for recognition logic
- Implementing a fully working Python lexer with live input and error handling

**Example:** The expression `x = 42 + y` is tokenized as:

| Character(s) | Token Type | Meaning |
|---|---|---|
| `x` | IDENTIFIER | Variable name |
| `=` | OPERATOR | Assignment |
| `42` | INTEGER | Whole number |
| `+` | OPERATOR | Addition |
| `y` | IDENTIFIER | Variable name |

---

## 🗂️ Token Types

The lexer recognizes **9 token types** for a simple calculator/expression language:

| # | Token | Description | Examples |
|---|-------|-------------|---------|
| 1 | `INTEGER` | One or more decimal digits | `0`, `42`, `999` |
| 2 | `FLOAT` | Digits, a dot, then more digits | `3.14`, `0.5` |
| 3 | `IDENTIFIER` | Starts with letter/underscore | `x`, `myVar`, `result_1` |
| 4 | `KEYWORD` | Reserved words | `if`, `while`, `let`, `return` |
| 5 | `OPERATOR` | Arithmetic and comparison symbols | `+` `-` `*` `/` `==` `!=` `<=` `>=` |
| 6 | `LPAREN` | Opening round bracket | `(` |
| 7 | `RPAREN` | Closing round bracket | `)` |
| 8 | `SEMICOLON` | Statement terminator | `;` |
| 9 | `ERROR` | Any unrecognized character | `@` `#` `$` |

> Whitespace is matched but silently discarded — never included in output.

---

## ⚙️ How It Works

### Token Pattern Order (Critical!)
Patterns are tried **top to bottom** — order matters:
- **FLOAT before INTEGER** — prevents `3.14` being split into `INTEGER . INTEGER`
- **KEYWORD before IDENTIFIER** — ensures `if` is not labelled as an identifier
- **Two-char operators before single-char** — ensures `==` is one token, not two `=`

### Core Implementation

```python
TOKEN_PATTERNS = [
    ('FLOAT',      r'[0-9]+\.[0-9]+'),
    ('INTEGER',    r'[0-9]+'),
    ('KEYWORD',    r'\b(if|while|let|return)\b'),
    ('IDENTIFIER', r'[a-zA-Z_][a-zA-Z0-9_]*'),
    ('OPERATOR',   r'==|!=|<=|>=|[+\-*/=<>]'),
    ('LPAREN',     r'\('),
    ('RPAREN',     r'\)'),
    ('SEMICOLON',  r';'),
    ('WHITESPACE', r'[ \t\n]+'),
    ('ERROR',      r'.'),
]

master_pattern = re.compile(
    '|'.join(f'(?P<{name}>{pattern})'
             for name, pattern in TOKEN_PATTERNS)
)

def lexer(source_code):
    tokens = []
    for match in master_pattern.finditer(source_code):
        token_type  = match.lastgroup
        token_value = match.group()
        if token_type == 'WHITESPACE':
            continue
        tokens.append((token_type, token_value))
    return tokens
```

---

## 🤖 DFA Design

DFAs (Deterministic Finite Automata) model how the lexer reads one character at a time and transitions between states.

### INTEGER
```
         digit              digit
[START] ────────> [IN_INT] ────────> [IN_INT] (loops)
                      |
                non-digit
                      v
                  [ACCEPT] → INTEGER
```

### FLOAT
```
         digit              '.'           digit
[START] ────────> [IN_INT] ──────> [SAW_DOT] ──────> [IN_FRAC] (loops)
                                                          |
                                                    non-digit
                                                          v
                                                      [ACCEPT] → FLOAT
```

### IDENTIFIER / KEYWORD
```
        letter or '_'     letter, digit, or '_'
[START] ─────────────> [IN_ID] ──────────────> [IN_ID] (loops)
                            |
                      anything else
                            v
                        [ACCEPT]
                            |
          in {if, while, let, return}? → KEYWORD
          otherwise?                  → IDENTIFIER
```

---

## ✅ Test Cases

| # | Input | Result | Notes |
|---|-------|--------|-------|
| 1 | `x = 42` | IDENTIFIER, OPERATOR, INTEGER | Basic assignment |
| 2 | `pi = 3.14` | IDENTIFIER, OPERATOR, FLOAT | Float correctly identified |
| 3 | `result = x + y * 2` | Mix of IDENTIFIER, OPERATOR, INTEGER | Arithmetic expression |
| 4 | `let total = 0` | KEYWORD, IDENTIFIER, OPERATOR, INTEGER | Keyword vs identifier |
| 5 | `if (x == 10)` | KEYWORD, LPAREN, IDENTIFIER, OPERATOR, INTEGER, RPAREN | Two-char operator |
| 6 | `x >= 5` | IDENTIFIER, OPERATOR(>=), INTEGER | Two-char operator `>=` |
| 7 | `x = 1; y = 2;` | ...SEMICOLON x2... | Semicolons as terminators |
| 8 | `x = @#$` | IDENTIFIER, OPERATOR, ERROR x3 | Graceful error handling |
| 9 | `   ` | (empty list) | Whitespace-only → no tokens |

---

## 🚀 How to Run

```bash
# Clone the repo
git clone https://github.com/khanrumnaz19-glitch/lexer-from-scratch.git
cd lexer-from-scratch

# Run the lexer
python lexer.py
```

- Type any expression at the `>>>` prompt
- Type `demo` to run all 10 built-in test cases automatically
- Type `quit` to exit

---

## 💡 Key Takeaways

- Pattern **order is critical** — specific/longer patterns must precede general/shorter ones
- **DFAs** provide a clean theoretical model for character-by-character recognition
- Python's `re` module implements DFA logic internally — understanding the theory makes debugging much easier
- A **catch-all ERROR pattern** ensures the lexer never crashes on unexpected input

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Module:** `re` (built-in regular expressions)
- **Theory:** Deterministic Finite Automata (DFA), Formal Language Theory
