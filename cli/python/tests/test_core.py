from myapp.core import do_thing

def test_do_thing():
    assert do_thing() == "hello world"