import importlib
import pytest
import sys
import json
import os

# Load parameters from the david directory
base_dir = os.path.dirname(os.path.abspath(__file__))
import_params_file = os.path.join(base_dir, "david", "import_test_params.json")
output_params_file = os.path.join(base_dir, "david", "output_test_params.json")

with open(import_params_file, "r") as f:
    import_params = json.load(f)

with open(output_params_file, "r") as f:
    output_params_data = json.load(f)
    output_params = [(item["file_name"], item["expected_lines"]) for item in output_params_data]

# Replacing requested scope="test" with scope="function" since pytest doesn't support "test" scope natively
@pytest.fixture(scope="function", name="regression")
def regression_fixture(request):
    script_name = getattr(request, "param", "hello_sharon")
    sys.modules.pop(script_name, None)
    yield script_name
    sys.modules.pop(script_name, None)

@pytest.mark.parametrize("regression", import_params, indirect=True)
def test_sanity_import_hello_sharon(regression):
    module = importlib.import_module(regression)
    assert module is not None

@pytest.mark.parametrize("regression, expected_lines", output_params, indirect=["regression"])
def test_sanity_happy_path_output(capsys, regression, expected_lines):
    importlib.import_module(regression)
    captured = capsys.readouterr()
    output_lines = [line.strip() for line in captured.out.splitlines() if line.strip()]
    
    assert len(output_lines) == len(expected_lines)
    for i, expected in enumerate(expected_lines):
        assert output_lines[i] == expected
