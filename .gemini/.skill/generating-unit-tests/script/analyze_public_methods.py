import ast
import sys
from typing import List, Optional

# Constants
MAX_FILE_LOC = 1000


class PublicMethodScanner(ast.NodeVisitor):
    """
    AST Visitor that traverses Python code to extract public method signatures.
    It tracks the class context to format outputs as 'ClassName.method_name(args)'.
    """

    def __init__(self) -> None:
        self.public_methods: List[str] = []
        self.current_class: Optional[str] = None

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        """Tracks the name of the class currently being traversed."""
        self.current_class = node.name
        self.generic_visit(node)
        self.current_class = None

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        """Extracts the signature of public functions and methods."""
        self._process_function(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        """Extracts the signature of public async functions and methods."""
        self._process_function(node)

    def _process_function(self, node: ast.AST) -> None:
        """Internal helper to process both sync and async functions."""
        if not self._is_private(node.name):
            signature = self._extract_signature(node)

            if self.current_class:
                self.public_methods.append(f"{self.current_class}.{signature}")
            else:
                self.public_methods.append(signature)

        self.generic_visit(node)

    @staticmethod
    def _is_private(name: str) -> bool:
        """Determines if a method name indicates it is private or magic."""
        return name.startswith('_')

    @staticmethod
    def _extract_signature(node: ast.FunctionDef) -> str:
        """Formats the function arguments into a readable signature, ignoring 'self'."""
        args = [arg.arg for arg in node.args.args if arg.arg != 'self']
        arg_string = ", ".join(args)
        return f"{node.name}({arg_string})"


def print_refactor_warning(filepath: str, total_lines: int) -> None:
    """Outputs a warning instructing the Agent to halt execution due to file size."""
    print(f"--- Analysis for {filepath} ---")
    print("\n[REFACTOR REQUIRED] File exceeds size limits.")
    print(f"Reason: This file has {total_lines} lines of code, exceeding the {MAX_FILE_LOC}-line limit.")
    print("AGENT INSTRUCTION: ABORT TEST GENERATION. Inform the user that this file is a 'God Module'. "
          "Suggest splitting the file into smaller modules before writing tests.")


def print_tasks(filepath: str, methods: List[str]) -> None:
    """Outputs the extracted methods as a To-Do list for the AI Agent."""
    print(f"--- Analysis for {filepath} ---")

    if not methods:
        print("No public methods found. End task.")
        return

    for idx, method in enumerate(methods, 1):
        print(f"Task {idx}: {method}")

    print("\nAGENT INSTRUCTION: Generate tests for the tasks above ONE BY ONE.")
    print("Use the arguments in the parentheses to figure out what test cases to write "
          "(e.g., negative numbers, empty strings, nulls).")


def process_file(filepath: str) -> None:
    """Main orchestrator: Reads the file, checks length, parses AST, and prints results."""
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            content = file.read()

        # 1. Gatekeeper Check
        total_lines = len(content.splitlines())
        if total_lines > MAX_FILE_LOC:
            print_refactor_warning(filepath, total_lines)
            return

        # 2. AST Parsing
        tree = ast.parse(content)
        scanner = PublicMethodScanner()
        scanner.visit(tree)

        # 3. Output Generation
        print_tasks(filepath, scanner.public_methods)

    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.", file=sys.stderr)
    except SyntaxError as e:
        print(f"Error: Syntax error in '{filepath}': {e}", file=sys.stderr)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_public_methods.py <file_path>", file=sys.stderr)
        sys.exit(1)

    process_file(sys.argv[1])