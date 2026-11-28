
import re
import json
from pathlib import Path
from collections import Counter
from bisect import bisect_right


# =====================================================
# 1. CONFIGURATION
# =====================================================

KEYWORDS = {
    "if", "else", "while", "int", "float"
}

TOKEN_SPECIFICATION = [
    # Comments
    ("COMMENT", r"//[^\r\n]*"),

    # Numbers: real must be before integer
    ("REAL", r"\d+\.\d+"),
    ("INTEGER", r"\d+"),

    # Identifiers
    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),

    # Relational operators: longest first
    ("RELATIONAL_OPERATOR", r"==|!=|<=|>=|<|>"),

    # Arithmetic operators
    ("ARITHMETIC_OPERATOR", r"[+\-*/]"),

    # Assignment operator
    ("ASSIGNMENT_OPERATOR", r"="),

    # Separators
    ("SEPARATOR", r"[;,(){}]"),

    # Whitespace
    ("WHITESPACE", r"\s+"),

    # Any unsupported character
    ("INVALID", r"."),
]


MASTER_PATTERN = re.compile(
    "|".join(
        f"(?P<{name}>{pattern})"
        for name, pattern in TOKEN_SPECIFICATION
    )
)


# =====================================================
# 2. SOURCE POSITION
# =====================================================

def get_line_starts(source):
    """Return the starting position of every source line."""

    starts = [0]

    for match in re.finditer(r"\n", source):
        starts.append(match.end())

    return starts


def get_location(position, line_starts):
    """Convert an absolute position into line and column."""

    index = bisect_right(line_starts, position) - 1

    line = index + 1
    column = position - line_starts[index] + 1

    return line, column


# =====================================================
# 3. LEXICAL ANALYZER
# =====================================================

def lexical_analysis(source_code):

    tokens = []
    errors = []

    line_starts = get_line_starts(source_code)

    for match in MASTER_PATTERN.finditer(source_code):

        token_type = match.lastgroup
        lexeme = match.group()

        position = match.start()

        line, column = get_location(
            position,
            line_starts
        )

        # Ignore whitespace and comments
        if token_type in ("WHITESPACE", "COMMENT"):
            continue

        # Check keywords
        if token_type == "IDENTIFIER" and lexeme in KEYWORDS:
            token_type = "KEYWORD"

        # Invalid character
        if token_type == "INVALID":

            errors.append({
                "lexeme": lexeme,
                "position": position,
                "line": line,
                "column": column
            })

            continue

        # Save valid token
        tokens.append({
            "type": token_type,
            "lexeme": lexeme,
            "position": position,
            "line": line,
            "column": column
        })

    return tokens, errors


# =====================================================
# 4. DISPLAY TOKENS
# =====================================================

def display_tokens(tokens):

    print("\n" + "=" * 75)
    print("LEXICAL TOKENS")
    print("=" * 75)

    if not tokens:
        print("No tokens found.")
        return

    print(
        f"{'TYPE':<25}"
        f"{'LEXEME':<20}"
        f"{'LINE':<10}"
        f"{'COLUMN':<10}"
    )

    print("-" * 75)

    for token in tokens:

        print(
            f"{token['type']:<25}"
            f"{token['lexeme']:<20}"
            f"{token['line']:<10}"
            f"{token['column']:<10}"
        )


# =====================================================
# 5. DISPLAY ERRORS
# =====================================================

def display_errors(errors):

    print("\n" + "=" * 75)
    print("LEXICAL ERRORS")
    print("=" * 75)

    if not errors:
        print("No lexical errors detected.")
        return

    for error in errors:

        print(
            f"Invalid character: '{error['lexeme']}' "
            f"| Line: {error['line']} "
            f"| Column: {error['column']}"
        )


# =====================================================
# 6. TOKEN STATISTICS
# =====================================================

def get_statistics(tokens):

    return Counter(
        token["type"] for token in tokens
    )


def display_statistics(tokens, errors):

    print("\n" + "=" * 75)
    print("TOKEN STATISTICS")
    print("=" * 75)

    statistics = get_statistics(tokens)

    print(f"Total valid tokens: {len(tokens)}")

    if statistics:

        for token_type, count in sorted(statistics.items()):

            print(f"{token_type:<25}: {count}")

    print(f"Total lexical errors: {len(errors)}")


# =====================================================
# 7. GENERATE TEXT REPORT
# =====================================================

def generate_text_report(source_name, tokens, errors):

    statistics = get_statistics(tokens)

    lines = []

    lines.append("=" * 65)
    lines.append("LEXICAL ANALYSIS REPORT")
    lines.append("=" * 65)

    lines.append(f"Source: {source_name}")
    lines.append("")

    lines.append("TOKENS")
    lines.append("-" * 65)

    for token in tokens:

        lines.append(
            f"{token['type']:<25} "
            f"{token['lexeme']:<15} "
            f"Line {token['line']}, "
            f"Column {token['column']}"
        )

    lines.append("")
    lines.append("LEXICAL ERRORS")
    lines.append("-" * 65)

    if errors:

        for error in errors:

            lines.append(
                f"Invalid '{error['lexeme']}' "
                f"at line {error['line']}, "
                f"column {error['column']}"
            )

    else:
        lines.append("No lexical errors detected.")

    lines.append("")
    lines.append("STATISTICS")
    lines.append("-" * 65)

    lines.append(f"Total valid tokens: {len(tokens)}")

    for token_type, count in sorted(statistics.items()):

        lines.append(f"{token_type}: {count}")

    lines.append(f"Total errors: {len(errors)}")

    lines.append("=" * 65)

    return "\n".join(lines)


# =====================================================
# 8. SAVE RESULTS
# =====================================================

def save_results(source_name, tokens, errors):

    output_directory = Path("results")

    output_directory.mkdir(exist_ok=True)

    source_stem = Path(source_name).stem

    text_path = output_directory / (
        source_stem + "_report.txt"
    )

    json_path = output_directory / (
        source_stem + "_results.json"
    )

    # Save readable report
    report = generate_text_report(
        source_name,
        tokens,
        errors
    )

    text_path.write_text(
        report,
        encoding="utf-8"
    )

    # Save structured results
    data = {
        "source": source_name,
        "tokens": tokens,
        "errors": errors,
        "statistics": dict(get_statistics(tokens)),
        "total_tokens": len(tokens),
        "total_errors": len(errors)
    }

    json_path.write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\nResults saved successfully!")

    print(f"Text report: {text_path}")
    print(f"JSON report: {json_path}")


# =====================================================
# 9. ANALYZE SOURCE CODE
# =====================================================

def analyze_source(source_code, source_name="Manual Input"):

    print("\n" + "=" * 75)
    print("SOURCE CODE")
    print("=" * 75)

    print(source_code)

    tokens, errors = lexical_analysis(source_code)

    display_tokens(tokens)
    display_errors(errors)
    display_statistics(tokens, errors)

    return tokens, errors


# =====================================================
# 10. READ EXTERNAL FILE
# =====================================================

def read_source_file():

    file_path = input(
        "\nEnter the source file path: "
    ).strip().strip('"')

    path = Path(file_path)

    if not path.is_file():

        print("Error: File not found.")
        return

    try:

        source_code = path.read_text(
            encoding="utf-8-sig"
        )

    except UnicodeDecodeError:

        try:
            source_code = path.read_text(
                encoding="cp1252"
            )

        except UnicodeDecodeError:
            print("Error: Unsupported file encoding.")
            return

    print("\nFile loaded successfully.")

    tokens, errors = analyze_source(
        source_code,
        path.name
    )

    save_results(
        path.name,
        tokens,
        errors
    )


# =====================================================
# 11. INTERACTIVE INPUT
# =====================================================

def analyze_manual_input():

    print("\nEnter your source code.")
    print("Write END on a separate line to finish.")

    lines = []

    while True:

        try:
            line = input()

            if line.strip().upper() == "END":
                break

            lines.append(line)

        except EOFError:
            break

    source_code = "\n".join(lines)

    if not source_code.strip():

        print("No source code entered.")
        return

    tokens, errors = analyze_source(source_code)

    save_results(
        "manual_input",
        tokens,
        errors
    )


# =====================================================
# 12. TEST CASES
# =====================================================

TEST_CASES = {

    "Test 1": "int x = 12;",

    "Test 2": "float result = 3.14 + value;",

    "Test 3": """if (x >= 10) {
    x = x - 1;
}""",

    "Test 4": "int 2x = 10;",

    "Test 5": "int x = 10 @ 2;;",

    "Test 6": """int x = 10; // initialize x
float y = 2.5;""",

    "Test 7": "a = b >= 10; c == d;",

    "Test 8": "x = y != 5;"
}


def run_all_tests():

    for test_name, source in TEST_CASES.items():

        print("\n\n" + "#" * 75)
        print(test_name.upper())
        print("#" * 75)

        analyze_source(source, test_name)


# =====================================================
# 13. MAIN MENU
# =====================================================

def main():

    while True:

        print("\n")
        print("=" * 55)
        print("          TP1 - LEXICAL ANALYZER")
        print("=" * 55)

        print("1. Run all test cases")
        print("2. Analyze custom source code")
        print("3. Analyze an external file")
        print("4. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":

            run_all_tests()

        elif choice == "2":

            analyze_manual_input()

        elif choice == "3":

            read_source_file()

        elif choice == "4":

            print("\nProgram terminated.")
            break

        else:

            print("Invalid choice. Please try again.")


# =====================================================
# PROGRAM ENTRY POINT
# =====================================================

if __name__ == "__main__":

    main()
