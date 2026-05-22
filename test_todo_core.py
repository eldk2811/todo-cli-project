import pytest

from todo_core import add_task, list_tasks, mark_done, clear_done


def test_add_task():
    tasks = []

    result = add_task(tasks, "study GitHub Actions")

    assert len(result) == 1
    assert result[0]["id"] == 1
    assert result[0]["title"] == "study GitHub Actions"
    assert result[0]["done"] == False


def test_list_tasks():
    tasks = [
        {"id": 1, "title": "study Python", "done": False},
        {"id": 2, "title": "write README", "done": True},
    ]

    result = list_tasks(tasks)

    assert result == tasks


def test_mark_done():
    tasks = [
        {"id": 1, "title": "study Python", "done": False}
    ]

    result = mark_done(tasks, 1)

    assert result[0]["done"] == True


def test_mark_done_task_not_found():
    tasks = [
        {"id": 1, "title": "study Python", "done": False}
    ]

    with pytest.raises(ValueError):
        mark_done(tasks, 99)


def test_clear_done():
    tasks = [
        {"id": 1, "title": "study Python", "done": False},
        {"id": 2, "title": "write README", "done": True},
    ]

    result = clear_done(tasks)

    assert len(result) == 1
    assert result[0]["id"] == 1
    assert result[0]["done"] == False
