"""The ``gallery-plot`` directive, and the script that renders its images.

A gallery plot is a card with an image, a caption and the code that draws it::

    .. gallery-plot:: umap-cell-types
       :title: Cell types on a UMAP
       :data: Bone marrow, 17,041 cells

       import cellestial as cl
       ...

The last expression of the code is the plot. Images are SVG. The ``:raster:`` option
draws a WebP instead, for plots with too many points for an SVG. ``:wide:`` gives the
card the full width.

Some of the datasets are too large
for a docs build, so building the site never draws: it uses the images committed
in ``_static/gallery`` and warns when the code has changed since they were drawn.

Draw the new and changed ones with ``python sphinx/_ext/gallery.py [name ...]``.
Names given on the command line are always drawn again. The one plot of a file on
disk, the brain atlas, expects ``brain.h5ad`` in the current directory.
"""

import ast
import functools
import hashlib
import html
import json
import re
import sys
import textwrap
from io import BytesIO
from pathlib import Path

from docutils import nodes
from docutils.parsers.rst import Directive, directives
from sphinx.util import logging

SOURCE_DIRECTORY = Path(__file__).resolve().parent.parent
GALLERY_PATH = SOURCE_DIRECTORY / "gallery.rst"
IMAGE_DIRECTORY = SOURCE_DIRECTORY / "_static" / "gallery"
MANIFEST_PATH = IMAGE_DIRECTORY / "manifest.json"
SCALE = 2  # sharp on high-density screens

logger = logging.getLogger(__name__)


def code_digest(code: str) -> str:
    return hashlib.sha256(code.strip().encode()).hexdigest()[:16]


def image_name(name: str, *, raster: bool) -> str:
    return f"{name}.webp" if raster else f"{name}.svg"


def image_tag(name: str, text: str, *, raster: bool) -> str:
    """Return the HTML of an image. The size of an SVG keeps the page still while it loads."""
    file_name = image_name(name, raster=raster)
    size = None
    if not raster:
        with (IMAGE_DIRECTORY / file_name).open(encoding="utf-8") as file:
            size = re.search(r'width="\d+" height="\d+"', file.read(300))
    return (
        f'<img src="_static/gallery/{file_name}" alt="{html.escape(text)}" loading="lazy"'
        f"{' ' + size[0] if size else ''} />"
    )


def read_manifest() -> dict[str, str]:
    return json.loads(MANIFEST_PATH.read_text()) if MANIFEST_PATH.exists() else {}


class GalleryPlot(Directive):
    """A card with the image of a plot, its caption and its code."""

    required_arguments = 1
    option_spec = {
        "title": directives.unchanged_required,
        "data": directives.unchanged_required,
        "wide": directives.flag,
        "raster": directives.flag,
    }
    has_content = True

    def run(self) -> list[nodes.Node]:
        name = self.arguments[0]
        title, data = self.options["title"], self.options["data"]
        if read_manifest().get(name) != code_digest("\n".join(self.content)):
            logger.warning("gallery image %s is out of date, run sphinx/_ext/gallery.py", name)
        card = nodes.container(
            ids=[name], classes=["cl-plot", *(["cl-plot-wide"] if "wide" in self.options else [])]
        )
        image = image_tag(name, f"{title}. {data}.", raster="raster" in self.options)
        lines = [
            ".. raw:: html",
            "",
            f"   {image}",
            "",
            ".. rst-class:: cl-plot-title",
            "",
            title,
            "",
            ".. rst-class:: cl-plot-data",
            "",
            data,
            "",
            ".. dropdown:: Show code",
            "",
            "   .. code-block:: python",
            "",
            *(f"      {line}" for line in self.content),
        ]
        self.state.nested_parse(
            type(self.content)(lines, source="gallery-plot"), self.content_offset, card
        )
        return [card]


def setup(app) -> dict[str, bool]:
    app.add_directive("gallery-plot", GalleryPlot)
    return {"parallel_read_safe": True}


def gallery_code() -> dict[str, str]:
    """Return the code of every gallery plot by name."""
    pattern = re.compile(
        r"^   \.\. gallery-plot:: (\S+)\n((?:      :.*\n)+)\n((?:(?:      .*)?\n)+)", re.MULTILINE
    )
    text = GALLERY_PATH.read_text() + "\n"
    return {match[1]: textwrap.dedent(match[3]).strip() for match in pattern.finditer(text)}


def run_code(code: str):
    """Execute the code like a notebook cell and return its last expression."""
    tree = ast.parse(code)
    last = ast.Expression(tree.body.pop().value)
    namespace: dict = {}
    exec(compile(tree, "<gallery>", "exec"), namespace)
    return eval(compile(last, "<gallery>", "eval"), namespace)


def raster_names() -> set[str]:
    """Return the names of the plots with the ``:raster:`` option."""
    pattern = re.compile(
        r"^   \.\. gallery-plot:: (\S+)\n(?:      :.*\n)*?      :raster:\n", re.MULTILINE
    )
    return set(pattern.findall(GALLERY_PATH.read_text()))


def save(plot, path: Path) -> None:
    if path.suffix == ".svg":
        path.write_text(plot.to_svg(), encoding="utf-8")
        return
    from PIL import Image

    buffer = BytesIO()
    plot.to_png(buffer, scale=SCALE)
    Image.open(buffer).convert("RGB").save(path, "WEBP", quality=88, method=6)


def draw(names: list[str]) -> None:
    import cellestial as cl

    # every example loads its own data; read each file once
    for loader in ("bone_marrow", "pbmc3k", "pancreas", "pbmc_cite", "human_lymph_node"):
        setattr(cl.datasets, loader, functools.cache(getattr(cl.datasets, loader)))
    manifest, code, raster = read_manifest(), gallery_code(), raster_names()
    for name in names or [name for name in code if manifest.get(name) != code_digest(code[name])]:
        path = IMAGE_DIRECTORY / image_name(name, raster=name in raster)
        save(run_code(code[name]), path)
        manifest[name] = code_digest(code[name])
        print(f"{name}: {path.stat().st_size / 1024:.0f} KB", flush=True)
        MANIFEST_PATH.write_text(
            json.dumps({key: manifest[key] for key in code if key in manifest}, indent=1) + "\n"
        )


if __name__ == "__main__":
    draw(sys.argv[1:])
