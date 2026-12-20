:html_theme.sidebar_secondary.remove:

.. container:: cl-hero-plot

   .. jupyter-execute::
      :hide-code:

      from ggrust import ggsize

      import cellestial as cl

      cl.umap(cl.datasets.pbmc3k(), "cell_type", axis_type="arrow") + ggsize(540, 345)

   .. raw:: html

      <p class="cl-hero-note">A live plot: hover a cell.</p>

.. raw:: html

   <p class="mobile-experience-notice">
     <strong>For the best experience,</strong><br />
     browse Cellestial website on a computer.
   </p>

   <p class="cl-eyebrow">Single-cell &middot; Spatial &middot; Interactive</p>

Cellestial |version|
====================

.. rst-class:: cl-lead

The *grammar of graphics* for single-cell omics.

.. raw:: html

   <p class="cl-intro">Interactive, highly customizable plots for single-cell and spatial omics in Python.
   AnnData, MuData, SpatialData and cytoplex Atlas in; ggplot-style plots with tooltips, zooming and panning out.</p>
   <div class="cl-actions">
     <a class="cl-btn cl-btn-primary" href="quickstart.html">Quickstart <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
     <a class="cl-btn" href="gallery.html">Gallery</a>
     <a class="cl-btn" href="API.html">API reference</a>
     <a class="cl-btn" href="migrating_from_scanpy.html">Migrating from Scanpy</a>
   </div>
   <ul class="cl-meta">
     <li><a href="https://pypi.org/project/cellestial/">PyPI</a></li>
     <li><a href="https://github.com/datavil/cellestial">GitHub</a></li>
     <li><a href="https://opensource.org/licenses/Apache-2.0">Apache 2.0</a></li>
     <li>Powered by <a href="https://www.pola.rs/"><b>Polars</b></a></li>
     <li>Graphics by <a href="https://ggrust.datavil.org/"><b>ggrust</b></a></li>
   </ul>

Fast at any size
----------------

.. raw:: html

   <a class="cl-scale" href="performance.html#example-2-million-cells">
     <span class="cl-scale-item"><b>2.1 million</b> cells</span>
     <span class="cl-scale-item"><b>29 GB</b> file</span>
     <span class="cl-scale-item"><b>1 second</b> per UMAP</span>
     <span class="cl-scale-item"><b>&lt; 1 GB</b> of memory</span>
     <span class="cl-scale-note">A human brain atlas colored by cell class on a laptop, read from a cytoplex store. A gene takes 2.6 seconds. See how <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></span>
   </a>

Install
-------
.. tab-set::

   .. tab-item:: pip
      :sync: pip

      .. code-block:: bash

         pip install cellestial

   .. tab-item:: uv
      :sync: uv

      .. code-block:: bash

         uv add cellestial

   .. tab-item:: poetry
      :sync: poetry

      .. code-block:: bash

         poetry add cellestial

To plot ``SpatialData`` objects, install the ``spatial`` extra, e.g.
``pip install "cellestial[spatial]"``. AnnData inputs, spatial ones included,
work without it.

Showcase
--------

.. raw:: html

   <div class="cl-show">
     <a class="cl-show-card" href="gallery.html#velocity-stream"><img src="_static/gallery/velocity-stream.svg" alt="" loading="lazy" /><span>RNA velocity</span></a>
     <a class="cl-show-card" href="gallery.html#spatial-brain"><img class="cl-show-full" src="_static/showcase-spatial.webp" alt="" loading="lazy" /><span>Spatial</span></a>
     <a class="cl-show-card" href="gallery.html#cluster-outlines"><img src="_static/gallery/cluster-outlines.svg" alt="" loading="lazy" /><span>Cluster outlines</span></a>
     <a class="cl-show-card" href="gallery.html#annotated-heatmap"><img src="_static/gallery/annotated-heatmap.svg" alt="" loading="lazy" /><span>Annotated heatmap</span></a>
     <a class="cl-show-card" href="gallery.html#dotplot"><img src="_static/gallery/dotplot.svg" alt="" loading="lazy" /><span>Dotplot</span></a>
     <a class="cl-show-card" href="gallery.html#stacked-violin"><img src="_static/gallery/stacked-violin.svg" alt="" loading="lazy" /><span>Stacked violin</span></a>
     <a class="cl-show-card" href="gallery.html#boxplot-brackets"><img src="_static/gallery/boxplot-brackets.svg" alt="" loading="lazy" /><span>Significance brackets</span></a>
     <a class="cl-show-card" href="gallery.html#volcano"><img src="_static/gallery/volcano.svg" alt="" loading="lazy" /><span>Volcano</span></a>
   </div>
   <p class="cl-more"><a href="gallery.html">See the full gallery <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a></p>

Why Cellestial
--------------

.. raw:: html

   <div class="cl-why">
     <div class="cl-why-card">
       <p class="cl-why-head"><i class="fa-solid fa-layer-group" aria-hidden="true"></i>Grammar of graphics</p>
       <p class="cl-why-text">Every plot is a ggplot-style object. Add layers, scales, themes and titles with <code>+</code>, instead of hunting for the right argument.</p>
       <a class="cl-why-link" href="features.html">Features <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
     </div>
     <div class="cl-why-card">
       <p class="cl-why-head"><i class="fa-solid fa-gears" aria-hidden="true"></i>Drawn in Rust</p>
       <p class="cl-why-text"><a href="https://ggrust.datavil.org/">ggrust</a>, the graphics backend, computes and draws in Rust: a typical plot of a million rows takes 65 ms.</p>
       <a class="cl-why-link" href="https://ggrust.datavil.org/benchmarks/">ggrust benchmarks <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
     </div>
     <div class="cl-why-card">
       <p class="cl-why-head"><i class="fa-solid fa-bolt" aria-hidden="true"></i>Data work in Polars</p>
       <p class="cl-why-text">A plot builds one small <a href="https://pola.rs/">Polars</a> table with only the columns it shows. The genes you do not plot stay where they are.</p>
       <a class="cl-why-link" href="performance.html">Performance <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
     </div>
     <div class="cl-why-card">
       <p class="cl-why-head"><i class="fa-solid fa-database" aria-hidden="true"></i>Larger than memory</p>
       <p class="cl-why-text">Keep millions of cells on disk and plot them from a <a href="https://github.com/datavil/cytoplex">cytoplex</a> store, with code you already know.</p>
       <a class="cl-why-link" href="quickstart.html#millions-of-cells">Millions of cells <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
     </div>
     <div class="cl-why-card">
       <p class="cl-why-head"><i class="fa-solid fa-dna" aria-hidden="true"></i>Your data as it is</p>
       <p class="cl-why-text">AnnData, MuData, SpatialData and cytoplex Atlas go straight in. One <code>key</code> takes a gene or a metadata column.</p>
       <a class="cl-why-link" href="quickstart.html">Quickstart <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
     </div>
     <div class="cl-why-card">
       <p class="cl-why-head"><i class="fa-solid fa-arrow-pointer" aria-hidden="true"></i>Interactive</p>
       <p class="cl-why-text">Tooltips come with the plots. Zoom and pan with <code>interactive=True</code>, in the notebook or a saved HTML file.</p>
       <a class="cl-why-link" href="features.html#interactivity">Interactivity <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
     </div>
     <div class="cl-why-card">
       <p class="cl-why-head"><i class="fa-solid fa-chart-column" aria-hidden="true"></i>Statistics included</p>
       <p class="cl-why-text">Significance brackets, dendrograms, marker genes and density, drawn in the same call or as one more layer.</p>
       <a class="cl-why-link" href="examples.html#distribution">Examples <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
     </div>
     <div class="cl-why-card">
       <p class="cl-why-head"><i class="fa-solid fa-equals" aria-hidden="true"></i>Predictable</p>
       <p class="cl-why-text"><code>umap</code> returns a plot, <code>umaps</code> a grid, always. A group keeps its color however many you plot.</p>
       <a class="cl-why-link" href="philosophy.html">Philosophy <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
     </div>
     <div class="cl-why-card">
       <p class="cl-why-head"><i class="fa-solid fa-file-export" aria-hidden="true"></i>Ready for publication</p>
       <p class="cl-why-text">Save to SVG, PDF, PNG or HTML at the exact size and resolution the journal asks for.</p>
       <a class="cl-why-link" href="features.html#saving-and-exporting">Saving <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
     </div>
   </div>

A taste
-------

Color a UMAP by cell type:

.. code-block:: python

   import cellestial as cl

   data = cl.datasets.pbmc3k()

   cl.umap(data, "cell_type", axis_type="arrow")

Pass a gene instead, and add to the plot with ``+``:

.. code-block:: python

   from ggrust import *

   cl.umap(data, "LYZ", axis_type="arrow") + ggtitle("LYZ") + ggsize(500, 400)

.. toctree::
   :hidden:

   API
   gallery
   features
   examples
   quickstart
   performance
   migrating_from_scanpy
   migrating_to_v1
   philosophy
