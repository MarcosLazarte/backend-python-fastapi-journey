from src.exercises.y2026_02.error_handling.ex05_read_lines_safe import read_lines_safe

def test_returns_empty_list_when_file_missing():
    assert read_lines_safe("data/does_not_exist.log") == []

def test_existing_file_returns_lines(tmp_path):
    file = tmp_path/"test.log"
    file.write_text("INFO test \nERROR fail\n")

    result = read_lines_safe(str(file))

    assert result == ["INFO test ", "ERROR fail"]