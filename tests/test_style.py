import matplotlib as mpl
import matplotlib.pyplot as plt


def test_style_loads_by_package_name():
    with plt.style.context("proj.yuBasic"):
        assert mpl.rcParams["xtick.direction"] == "in"
        assert mpl.rcParams["savefig.dpi"] == 300
