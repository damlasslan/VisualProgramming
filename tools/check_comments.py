"""Check that every line of code in the course files has an explanatory comment.

Usage (from the repository root):
    python tools/check_comments.py
A line counts as code when it holds a Python token other than a comment.
It passes when it has its own # comment at the end of the line.
Lines inside a multi-line string cannot hold a comment and are skipped.
"""
import io  # read a string like a file
import sys  # exit codes
import tokenize  # splits Python code into tokens
from pathlib import Path  # file path helper

ROOT = Path(__file__).resolve().parent.parent  # repository root folder
SKIP = {tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT,  # tokens that are not code ...
        tokenize.DEDENT, tokenize.ENDMARKER, tokenize.ENCODING}  # ... continued


def missing_lines(path):  # check one file
    """Return the line numbers of code lines without a comment."""
    source = path.read_text(encoding="utf-8")  # read the file as text
    tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))  # split into tokens
    code, commented, statement = set(), set(), []  # line sets and the current statement's tokens
    for tok in tokens:  # walk every token
        if tok.type == tokenize.COMMENT:  # a # comment
            commented.add(tok.start[0])  # remember its line
        elif tok.type == tokenize.NEWLINE:  # end of one statement
            docstring = len(statement) == 1 and statement[0].type == tokenize.STRING  # a lone string explains itself
            if not docstring:  # ordinary code
                for t in statement:  # every token of the statement
                    code.add(t.end[0])  # the line where the token ends must carry a comment
            statement = []  # start collecting the next statement
        elif tok.type not in SKIP:  # a real code token
            statement.append(tok)  # collect it
    return sorted(code - commented)  # code lines that have no comment


def main():  # check every file and print a summary
    files = sorted(p for p in ROOT.rglob("*.py") if ".venv" not in p.parts)  # every course file
    bad = 0  # number of lines without a comment
    for path in files:  # check each file
        lines = missing_lines(path)  # code lines lacking comments
        for n in lines:  # report each one
            print(f"{path.relative_to(ROOT)}:{n}")  # file:line format opens in VS Code
        bad += len(lines)  # add to the total
    print(f"{len(files)} files checked, {bad} code lines without a comment")  # summary
    return 1 if bad else 0  # non-zero exit code fails CI


if __name__ == "__main__":  # run only when started as a script
    sys.exit(main())  # exit with the result code
