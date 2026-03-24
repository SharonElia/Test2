# Testing Rules

This document outlines the testing standards for the project. It is divided into **General Project Rules** (applying to the whole test suite) and **Rules for Each Test** (applying to individual test functions).

---

## 1. General Project Testing Rules

These rules apply to the testing environment and file structure as a whole:

- **Framework:** We use **Pytest** as our exclusive testing framework. You can run the entire suite using the standard `pytest` command in the terminal.
- **File Naming:** Every test file must be named with a `_test.py` suffix (e.g., `sanity_test.py`) or a `test_` prefix. This ensures Pytest can automatically discover them.
- **Isolation:** The test suite must be entirely independent. Running one test should never affect the outcome of another. Do not rely on global state that carries over between test files.
- **Execution:** Tests should be fast and reliable. Avoid hardcoded sleep times; use mocking or proper waiting mechanisms if dealing with asynchronous code in the future.

---

## 2. Rules for Each Individual Test

When writing a specific test function (e.g., inside `sanity_test.py`), you must adhere to the following strict guidelines:

### A. Function Naming
- Every test function **must** begin with `test_`.
- The name should be descriptive of what is being tested and the expected outcome (e.g., `test_sanity_happy_path_output`).

### B. Module Isolation & Reloading (Critical)
Many scripts in this project execute their logic at the top level immediately upon import. To ensure the script runs fresh for **every single test**:
1. Check if the module is already in `sys.modules`.
2. If it is, delete it from `sys.modules`.
3. Use `importlib.import_module()` to perform the import inside the test function.

**Example:**
```python
import sys
import importlib

def test_example_logic():
    module_name = "example_script"
    if module_name in sys.modules:
        del sys.modules[module_name]
    
    # This triggers the fresh top-level execution of the script
    importlib.import_module(module_name)
```

### C. Standard Output Capture
If the code being tested outputs to the console directly (via `print` statements):
- You must inject Pytest's `capsys` fixture into your test method.
- Capture the text using `captured = capsys.readouterr()`.
- Strip whitespace and empty lines to prevent brittle tests across different operating systems.

**Example:**
```python
def test_console_output(capsys):
    # ... [Execute module reloading step here] ...
    
    captured = capsys.readouterr()
    output_lines = [line.strip() for line in captured.out.splitlines() if line.strip()]
```

### D. Clear Assertions
- Every test must have at least one valid `assert` statement.
- Validate both the length of collections (e.g., number of output lines) and the exact content.
- Let Pytest handle assertion failures; do not wrap asserts in try/except blocks to print custom messages unless absolutely necessary.

---

## 3. AI Prompt for Generating New Tests

If you are using an AI assistant to generate a new test, copy and paste the prompt below, replacing the bracketed sections with your specific script details:

```text
Please write a new Pytest sanity test for my Python script.

**Script Details:**
- Script File Name: `[YOUR_SCRIPT_NAME.py]`
- Expected Console Output: `[INSERT EXPECTED OUTPUT HERE, or "None output expected"]`
- Main Behavior to Test: `[e.g., Verify it prints the correct calculation / Verify the module imports successfully without crashing]`

**Testing Rules Required:**
Please strictly follow these project testing rules:
1. **Naming:** Name the file `[YOUR_SCRIPT_NAME]_test.py`. Name the test functions starting with `test_`.
2. **Framework:** Use `pytest`.
3. **Module Loading:** The script executes at the top level. Before importing it in the test, you MUST isolate it by checking if it's in `sys.modules` and deleting it:
   ```python
   if "[YOUR_SCRIPT_NAME]" in sys.modules:
       del sys.modules["[YOUR_SCRIPT_NAME]"]
   importlib.import_module("[YOUR_SCRIPT_NAME]")
   ```
4. **Standard Output:** Use the `capsys` fixture to capture standard output and verify the stripped lines against the expected output list.
5. Create assertions checking both the successful module loading and the exact captured output lines.
```
