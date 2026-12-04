
import json
import task_manager


def test_add_task(monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.json"
    monkeypatch.setattr(task_manager, "TASKS_FILE", file_path)

    task_manager.add_task("Learn Python")

    tasks = json.loads(file_path.read_text())

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Learn Python"
    assert tasks[0]["status"] == "pending"


def test_complete_task(monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.json"
    monkeypatch.setattr(task_manager, "TASKS_FILE", file_path)

    task_manager.add_task("Study Python")
    task_manager.complete_task(1)

    tasks = json.loads(file_path.read_text())

    assert tasks[0]["status"] == "completed"


def test_delete_task(monkeypatch, tmp_path):
    file_path = tmp_path / "tasks.json"
    monkeypatch.setattr(task_manager, "TASKS_FILE", file_path)

    task_manager.add_task("Complete assignment")
    task_manager.delete_task(1)

    tasks = json.loads(file_path.read_text())

    assert len(tasks) == 0


def test_filter_by_status(monkeypatch, tmp_path, capsys):
    file_path = tmp_path / "tasks.json"
    monkeypatch.setattr(task_manager, "TASKS_FILE", file_path)

    task_manager.add_task("Learn Python")
    task_manager.add_task("Learn Java")
    task_manager.complete_task(1)

    task_manager.list_tasks(status="completed")

    output = capsys.readouterr().out

    assert "Learn Python" in output
    assert "Learn Java" not in output
