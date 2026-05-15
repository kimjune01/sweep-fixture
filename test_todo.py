from todo import add_todo

def test_add_one():
    assert add_todo([], "a") == ["a"]

def test_add_two():
    assert add_todo(["a"], "b") == ["a", "b"]
