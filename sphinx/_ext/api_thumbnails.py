"""Render a small PNG of each API function's first docstring example.

The API page shows these on hover (and inline on touch screens) instead of
loading every function page in a frame. Thumbnails are cached by a hash of the
example code, so a build only renders the ones whose example changed.

Run on its own with ``python sphinx/_ext/api_thumbnails.py [name ...]``.
"""

import ast
import hashlib
import inspect
import json
import re
import sys
from pathlib import Path

THUMBNAIL_DIRECTORY = Path(__file__).resolve().parent.parent / "_static" / "api-thumbnails"
MANIFEST_PATH = THUMBNAIL_DIRECTORY / "manifest.json"
WIDTH, HEIGHT = 360, 270  # rendered at 2x for sharp hover previews

EXAMPLE_BLOCK = re.compile(r"\.\. jupyter-execute ?::\n((?:[ \t]*:[^\n]*\n)*)\n((?:(?:[ \t]+[^\n]*)?\n)+)")


def first_example(function) -> str | None:
    """Return the code of the first jupyter-execute block in the docstring."""
    docstring = inspect.getdoc(function) or ""
    match = EXAMPLE_BLOCK.search(docstring + "\n")
    if not match:
        return None
    lines = match.group(2).rstrip().splitlines()
    indent = min(len(line) - len(line.lstrip()) for line in lines if line.strip())
    return "\n".join(line[indent:] for line in lines)


def run_example(code: str):
    """Execute the code like a notebook cell and return its last expression."""
    tree = ast.parse(code)
    namespace: dict = {}
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last = ast.Expression(tree.body.pop().value)
        exec(compile(tree, "<example>", "exec"), namespace)
        return eval(compile(last, "<example>", "eval"), namespace)
    exec(compile(tree, "<example>", "exec"), namespace)
    return None


def render(name: str, function, manifest: dict) -> None:
    code = first_example(function)
    if code is None:
        return
    digest = hashlib.sha256(code.encode()).hexdigest()[:16]
    target = THUMBNAIL_DIRECTORY / f"{name}.png"
    if manifest.get(name) == digest and target.exists():
        return
    plot = run_example(code)
    if not hasattr(plot, "to_png"):
        manifest.pop(name, None)
        return
    # same pixels either way; a grid gets twice the layout room so its panels do not squash
    is_grid = "SupPlots" in type(plot).__name__
    zoom = 1 if is_grid else 2
    plot.to_png(str(target), w=WIDTH * 2 // zoom, h=HEIGHT * 2 // zoom, unit="px", scale=zoom)
    shrink(target)
    manifest[name] = digest


def shrink(path: Path) -> None:
    """Re-save as a 256-colour PNG: plots are opaque and flat, so this is about 3x smaller."""
    from PIL import Image

    image = Image.open(path).convert("RGB")
    palette = image.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    palette.save(path, "PNG", optimize=True)


def build(names: list[str] | None = None) -> None:
    import scanpy as scanpy_module

    import cellestial

    scanpy_module.settings.datasetdir = Path.home() / ".cache" / "cellestial" / "datasets"
    THUMBNAIL_DIRECTORY.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST_PATH.read_text()) if MANIFEST_PATH.exists() else {}
    for name in names or sorted(cellestial.__all__):
        function = getattr(cellestial, name, None)
        if not inspect.isfunction(function):
            continue
        try:
            render(name, function, manifest)
        except Exception as error:  # one broken example must not stop the build
            print(f"api thumbnail for {name} skipped: {error}", file=sys.stderr)
    MANIFEST_PATH.write_text(json.dumps(dict(sorted(manifest.items())), indent=1) + "\n")


def setup(app):
    app.connect("builder-inited", lambda app: build())
    return {"parallel_read_safe": True}


if __name__ == "__main__":
    build(sys.argv[1:] or None)
