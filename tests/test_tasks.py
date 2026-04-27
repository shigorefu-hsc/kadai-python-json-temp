import contextlib
import io
import json
import runpy
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_script(script_path, monkeypatch, stdin_value=None):
    script_path = Path(script_path)
    output = io.StringIO()

    if stdin_value is not None:
        monkeypatch.setattr("builtins.input", lambda prompt="": stdin_value)

    monkeypatch.chdir(script_path.parent)
    with contextlib.redirect_stdout(output):
        globals_after_run = runpy.run_path(str(script_path), run_name="__main__")

    return globals_after_run, output.getvalue()


def test_task01_creates_student_dicts_and_prints_them(monkeypatch):
    globals_after_run, output = run_script(ROOT / "task01" / "task01.py", monkeypatch)

    students = globals_after_run.get("students")
    assert isinstance(students, list), "students はリストにしてください"
    assert len(students) >= 9, "9人分の学生辞書を students に入れてください"

    for student in students:
        assert isinstance(student, dict), "students の中には辞書を入れてください"
        assert {"名前", "年齢", "コース"} <= set(student), "辞書には 名前, 年齢, コース のキーが必要です"
        assert isinstance(student["年齢"], int), "年齢は文字列ではなく int にしてください"

    for name in ["田中", "佐藤", "鈴木", "高橋", "伊藤", "山本", "中村", "小林", "加藤"]:
        assert name in output, f"{name} を表示してください"


def test_task02_loads_json_and_prints_all_students(monkeypatch):
    globals_after_run, output = run_script(ROOT / "task02" / "task02.py", monkeypatch)

    expected_students = json.loads((ROOT / "task02" / "students.json").read_text(encoding="utf-8"))
    students = globals_after_run.get("students")

    assert students == expected_students, "students.json を json.load() で読み込んで students に入れてください"

    for student in expected_students:
        for value in student.values():
            assert str(value) in output, f"{value} を表示してください"


def test_task03_filters_students_by_score_and_saves_json(monkeypatch):
    output_path = ROOT / "task03" / "score_filter.json"
    if output_path.exists():
        output_path.unlink()

    globals_after_run, _ = run_script(ROOT / "task03" / "task03.py", monkeypatch, stdin_value="85")

    expected_students = json.loads((ROOT / "task03" / "students.json").read_text(encoding="utf-8"))
    expected_filtered = [student for student in expected_students if student["点数"] >= 85]

    students = globals_after_run.get("students")
    filtered = globals_after_run.get("filtered")

    assert students == expected_students, "students.json を読み込んで students に入れてください"
    assert filtered == expected_filtered, "入力した点数以上の学生だけを filtered に入れてください"
    assert output_path.exists(), "score_filter.json を作成してください"

    saved = json.loads(output_path.read_text(encoding="utf-8"))
    assert saved == expected_filtered, "score_filter.json に filtered の内容を保存してください"
