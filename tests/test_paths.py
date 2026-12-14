import proj


def test_root_is_repo_root():
    assert (proj.ROOT / "pyproject.toml").is_file()


def test_standard_dirs_exist():
    assert proj.DATA.is_dir()
    assert proj.FIGS.is_dir()
