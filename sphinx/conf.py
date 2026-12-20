import os
import sys
import unittest.mock as mock
from datetime import datetime
from importlib.metadata import version as get_version

# Add the project root to sys.path
sys.path.insert(0, os.path.abspath(".."))  # noqa: PTH100
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ext"))  # noqa: PTH100, PTH118, PTH120
templates_path = [os.path.join(os.path.abspath("."), "_templates")]  # noqa: PTH100, PTH118

# cellestial must be installed in the env
version = get_version("cellestial")
release = get_version("cellestial")
rst_prolog = """
.. role:: gray
   :class: gray
"""
rst_epilog = f".. |version| replace:: :gray:`v{release}`"


class BetterMock(mock.MagicMock):
    def __add__(self, other):
        return self

    def __radd__(self, other):
        return self

    def __call__(self, *args, **kwargs):
        return self

    def __bool__(self):
        return True

    def __or__(self, other):
        return self

    def __ror__(self, other):
        return self


# Explicitly set __bool__ on the class to prevent MagicMock from overriding it
# BetterMock.__bool__ = lambda self: True

# Only mock ggrust manually, let autodoc_mock_imports handle the rest
PlotSpec = type("PlotSpec", (), {"__module__": "ggrust.plot.core"})
SupPlotsSpec = type("SupPlotsSpec", (), {"__module__": "ggrust.plot.subplots"})
FeatureSpec = type("FeatureSpec", (), {"__module__": "ggrust.plot.core"})
LayerSpec = type("LayerSpec", (), {"__module__": "ggrust.plot.core"})

for mod_name in [
    "ggrust",
    "ggrust.errors",
    "ggrust.plot",
    "ggrust.plot.core",
    "ggrust.plot.subplots",
]:
    mod_mock = BetterMock()
    mod_mock.PlotSpec = PlotSpec
    mod_mock.SupPlotsSpec = SupPlotsSpec
    mod_mock.FeatureSpec = FeatureSpec
    mod_mock.LayerSpec = LayerSpec
    sys.modules[mod_name] = mod_mock

# autodoc_mock_imports = [
#     "anndata",
#     "skimage",
#     "scipy",
#     "numpy",
#     "pandas",
#     "matplotlib",
#     "seaborn",
#     "sklearn",
#     "tqdm",
#     "pyarrow",
#     "scanpy",
#     "scvelo",
# ]

# -- Project information -----------------------------------------------------

project = "cellestial"
copyright = f"{datetime.now().year}, datavil"
author = "Zaf4"

# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.intersphinx",
    "sphinx.ext.autosummary",
    "jupyter_sphinx",
    "sphinx.ext.githubpages",
    "sphinx_copybutton",
    "sphinx_design",
    "api_thumbnails",  # sphinx/_ext: hover thumbnails on the API page
    "gallery",  # sphinx/_ext: the cards of the gallery page
]


autosummary_generate = True
add_module_names = False

# Autodoc settings
autodoc_default_options = {
    "members": True,
    "undoc-members": True,
    "show-inheritance": True,
    "member-order": "bysource",
}
autodoc_preserve_defaults = True
autodoc_typehints_format = "short"


# -- Options for HTML output -------------------------------------------------
html_show_sourcelink = False
html_title = ""
html_scaled_image_link = False  # a click on an image opens nothing
html_theme = "pydata_sphinx_theme"
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_js_files = ["custom.js"]

html_theme_options = {
    "logo": {
        "text": "Cellestial",
        "image_light": "_static/cellestial-mark-light.svg",
        "image_dark": "_static/cellestial-mark-dark.svg",
    },
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/datavil/cellestial",
            "icon": "fa-brands fa-github",
            "type": "fontawesome",
        },
        {
            "name": "PyPI",
            "url": "https://pypi.org/project/cellestial",
            "icon": "_static/pypi.svg",
            "type": "local",
        },
    ],
    "navbar_start": ["navbar-logo"],
    "navbar_center": ["navbar-nav"],
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    "navbar_align": "left",
    "header_links_before_dropdown": 3,
    "search_bar_text": "Search",
    "pygments_light_style": "xcode",
    "pygments_dark_style": "material",
    "show_nav_level": 0,
    "use_edit_page_button": False,
    "announcement": None,
    "show_prev_next": False,
    "footer_start": ["copyright"],
    "footer_center": ["sphinx-version"],
    "footer_end": ["theme-version"],
}

html_favicon = "_static/cellestial-favicon.svg"

html_sidebars = {
    "**": [],  # no search, links, etc. on any page
}

# Napoleon settings
napoleon_google_docstring = True
napoleon_numpy_docstring = True
napoleon_use_param = True
napoleon_use_rtype = False
napoleon_preprocess_types = True
napoleon_type_aliases = None
napoleon_attr_annotations = True
napoleon_type_aliases = {
    "PlotSpec": ":py:class:`ggrust.plot.core.PlotSpec`",
    "FeatureSpec": ":py:class:`ggrust.plot.core.FeatureSpec`",
    "LayerSpec": ":py:class:`ggrust.plot.core.LayerSpec`",
    "SupPlotsSpec": ":py:class:`ggrust.plot.core.SupPlotsSpec`",
}

napoleon_type_aliases = {
    "PlotSpec": ":py:class:`~ggrust.plot.core.PlotSpec`",
    "AnnData": ":py:class:`~anndata.AnnData`",
}

python_use_unqualified_type_names = True


intersphinx_mapping = {
    "lets_plot": ("https://lets-plot.org/", None),
    "anndata": ("https://anndata.readthedocs.io/en/latest/", "../assets/anndata-objects.inv"),
    "polars": ("https://docs.pola.rs/api/python/stable/", None),
}

add_module_names = False


# Files jupyter_sphinx links on every page for features this site does not use. The
# thebelab files are not even copied, so they ended in 404 errors. The other two load
# Jupyter widgets: remove them from this list if a page ever shows one.
UNUSED_FILES = ("thebelab", "require.min.js", "embed-amd.js")


def drop_unused_files(app, pagename, templatename, context, doctree):
    """Remove the links to the unused files of jupyter_sphinx."""
    for key in ("script_files", "css_files"):
        context[key] = [
            file
            for file in context[key]
            if not any(name in str(file.filename) for name in UNUSED_FILES)
        ]


def setup(app):
    app.connect("html-page-context", drop_unused_files)
