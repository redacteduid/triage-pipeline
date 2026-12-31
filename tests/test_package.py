import triage_pipeline
from triage_pipeline.__main__ import main


def test_version_is_set() -> None:
    assert isinstance(triage_pipeline.__version__, str)
    assert triage_pipeline.__version__


def test_main_runs() -> None:
    main()
