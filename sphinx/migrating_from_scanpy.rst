Migrating from Scanpy
=====================

Cellestial replaces ``scanpy.pl`` with ggrust-based plotting functions
that return composable plot objects. Data too large for memory can be plotted too,
see :doc:`performance`.

.. jupyter-execute::
   :hide-code:

   import scanpy as sc
   from pathlib import Path
   from ggrust import *

   import cellestial as cl

   sc.settings.verbosity = 0

   data = cl.datasets.bone_marrow()
   spatial_data = cl.datasets.human_lymph_node()
   migrating_mobile_example_dir = Path("sphinx/_static/mobile/migrating-from-scanpy")
   migrating_mobile_example_dir.mkdir(parents=True, exist_ok=True)

   def save_migrating_mobile_svg(plot, filename):
      (migrating_mobile_example_dir / filename).write_text(plot.to_svg(), encoding="utf-8")
      return plot

   adata = data
   spatial_adata = spatial_data

   markers = [
      "PSAP", "LYZ", "CST3",
      "CD79A", "CD79B",
      "IL7R", "CD3D", "CD3E", "CD4",
      "CD8A", "CD8B",
      "NKG7", "GNLY", "KLRD1",
      "HLA-DRA", "FCER1A",
   ]


Key Differences
---------------

A handful of mental shifts cover most of the migration:

.. raw:: html

   <div class="cl-diff-grid">
     <div class="cl-diff">
       <p class="cl-diff-head"><span>01</span>Functions return plot objects</p>
       <p class="cl-diff-pair"><span>scanpy</span><code class="cl-was">sc.pl.umap(adata)</code></p>
       <p class="cl-diff-pair"><span>cellestial</span><code class="cl-now">cl.umap(data) + ggtitle("UMAP")</code></p>
       <p class="cl-diff-text"><code class="literal">cl.umap(...)</code> returns a ggrust <code class="literal">PlotSpec</code>. Add titles, themes, scales and extra layers with <code class="literal">+</code>. The function returns the plot; display or save it explicitly as needed.</p>
     </div>
     <div class="cl-diff">
       <p class="cl-diff-head"><span>02</span>One color slot, named key</p>
       <p class="cl-diff-pair"><span>scanpy</span><code class="cl-was">color="leiden"</code></p>
       <p class="cl-diff-pair"><span>cellestial</span><code class="cl-now">key="leiden"</code></p>
       <p class="cl-diff-text">The <code class="literal">key</code> can be either a metadata column (cluster, cell type) or a gene name; Cellestial picks the right scale automatically.</p>
     </div>
     <div class="cl-diff">
       <p class="cl-diff-head"><span>03</span>Multiple panels use the plural</p>
       <p class="cl-diff-pair"><span>scanpy</span><code class="cl-was">sc.pl.umap(adata, color=[...])</code></p>
       <p class="cl-diff-pair"><span>cellestial</span><code class="cl-now">cl.umaps(data, keys=[...])</code></p>
       <p class="cl-diff-text">Where <code class="literal">sc.pl.umap</code> accepts a list of colors and tiles the result, Cellestial exposes a separate <code class="literal">cl.umaps</code> (and <code class="literal">cl.tsnes</code>, <code class="literal">cl.pcas</code>, <code class="literal">cl.violins</code>, ...).</p>
     </div>
     <div class="cl-diff">
       <p class="cl-diff-head"><span>04</span>Snake case parameters</p>
       <p class="cl-diff-pair"><span>scanpy</span><code class="cl-was">groupby=, var_names=</code></p>
       <p class="cl-diff-pair"><span>cellestial</span><code class="cl-now">group_by=, keys=</code></p>
       <p class="cl-diff-text"><code class="literal">groupby</code> becomes <code class="literal">group_by</code>, <code class="literal">var_names</code> becomes <code class="literal">keys</code>.</p>
     </div>
     <div class="cl-diff">
       <p class="cl-diff-head"><span>05</span>Saving is a separate call</p>
       <p class="cl-diff-pair"><span>scanpy</span><code class="cl-was">save="_leiden.png"</code></p>
       <p class="cl-diff-pair"><span>cellestial</span><code class="cl-now">cl.save(plot, "umap.png")</code></p>
       <p class="cl-diff-text">Use <code class="literal">cl.save</code> instead of passing <code class="literal">save=</code> to the plotting function.</p>
     </div>
     <div class="cl-diff">
       <p class="cl-diff-head"><span>06</span>Interactive by default</p>
       <p class="cl-diff-pair"><span>scanpy</span><code class="cl-was">static figure</code></p>
       <p class="cl-diff-pair"><span>cellestial</span><code class="cl-now">tooltips, zoom, pan</code></p>
       <p class="cl-diff-text">Tooltips, zoom and pan ship with every plot through the ggrust toolbar.</p>
     </div>
   </div>


Function Reference
------------------

.. list-table::
   :header-rows: 1
   :widths: 30 30 40
   :class: cl-map-table

   * - Scanpy
     - Cellestial
     - Notes
   * - ``sc.pl.umap``
     - ``cl.umap`` / ``cl.umaps``
     - ``color=`` → ``key=``. Use the plural for multi-key panels.
   * - ``sc.pl.tsne``
     - ``cl.tsne`` / ``cl.tsnes``
     -
   * - ``sc.pl.pca``
     - ``cl.pca`` / ``cl.pcas``
     -
   * - ``sc.pl.embedding``
     - ``cl.dimensional`` / ``cl.dimensionals``
     - ``basis=`` → ``embedding_key=``.
   * - ``sc.pl.embedding_density``
     - ``cl.embedding_density``
     - ``basis=`` → ``embedding_key=``, ``groupby=`` → ``group_by=``.
   * - ``sc.pl.scatter``
     - ``cl.scatter``
     - Takes a ggrust ``aes(x=..., y=..., color=...)`` mapping.
   * - ``sc.pl.dotplot``
     - ``cl.dotplot``
     - ``var_names=`` → ``keys=``, ``groupby=`` → ``group_by=``.
   * - ``sc.pl.heatmap``
     - ``cl.heatmap``
     - Built-in dendrogram via ``dendrogram=True``.
   * - ``sc.pl.matrixplot``
     - ``cl.matrixplot``
     -
   * - ``sc.pl.stacked_violin``
     - ``cl.stacked_violin``
     -
   * - ``sc.pl.tracksplot``
     - ``cl.tracksplot``
     - ``var_names=`` → ``keys=``, ``groupby=`` → ``group_by=``.
   * - ``sc.pl.violin``
     - ``cl.violin`` / ``cl.violins``
     - ``keys=`` → ``key=``. Pair with ``cl.bracket`` for significance.
   * - ``sc.pl.spatial``
     - ``cl.spatial`` / ``cl.spatials``
     -
   * - ``sc.pl.highest_expr_genes``
     - ``cl.highest_expressed_genes``
     -
   * - ``sc.pl.rank_genes_groups``
     - ``cl.volcano`` / ``cl.volcanos``
     - Use ``cl.volcano`` / ``cl.volcanos`` for differential expression results.


Worked Examples
---------------

UMAP by cluster
~~~~~~~~~~~~~~~

.. tab-set::

   .. tab-item:: Scanpy
      :sync: scanpy

      .. jupyter-execute::

         sc.pl.umap(
             adata,
             color="leiden",
             legend_loc="on data",
         )

   .. tab-item:: Cellestial
      :sync: cellestial

      .. code-block:: python

         cl.umap(
             data,
             key="leiden",
             legend_ondata=True,
         )

      .. jupyter-execute::
         :hide-code:

         save_migrating_mobile_svg(
             cl.umap(
                 data,
                 key="leiden",
                 legend_ondata=True,
             ),
             "umap-by-cluster.svg",
         )

      .. raw:: html

         <img class="mobile-plot" src="_static/mobile/migrating-from-scanpy/umap-by-cluster.svg" alt="Cellestial UMAP by cluster example" loading="lazy" />


UMAP by gene, multi-panel
~~~~~~~~~~~~~~~~~~~~~~~~~

.. tab-set::

   .. tab-item:: Scanpy
      :sync: scanpy

      .. jupyter-execute::

         sc.pl.umap(
             adata,
             color=["MS4A1", "CD3D", "NKG7"],
         )

   .. tab-item:: Cellestial
      :sync: cellestial

      .. code-block:: python

         cl.umaps(
             data,
             keys=["MS4A1", "CD3D", "NKG7"],
         )

      .. jupyter-execute::
         :hide-code:

         save_migrating_mobile_svg(
             cl.umaps(
                 data,
                 keys=["MS4A1", "CD3D", "NKG7"],
             ),
             "umap-by-gene-grid.svg",
         )

      .. raw:: html

         <img class="mobile-plot" src="_static/mobile/migrating-from-scanpy/umap-by-gene-grid.svg" alt="Cellestial UMAP gene grid example" loading="lazy" />


Dotplot of marker genes
~~~~~~~~~~~~~~~~~~~~~~~

.. tab-set::

   .. tab-item:: Scanpy
      :sync: scanpy

      .. jupyter-execute::

         sc.pl.dotplot(
             adata,
             var_names=markers,
             groupby="cell_type_lvl1",
             dendrogram=True,
         )

   .. tab-item:: Cellestial
      :sync: cellestial

      .. code-block:: python

         cl.dotplot(
             data,
             keys=markers,
             group_by="cell_type_lvl1",
             dendrogram=True,
         )

      .. jupyter-execute::
         :hide-code:

         save_migrating_mobile_svg(
             cl.dotplot(
                 data,
                 keys=markers,
                 group_by="cell_type_lvl1",
                 dendrogram=True,
             ),
             "dotplot-marker-genes.svg",
         )

      .. raw:: html

         <img class="mobile-plot" src="_static/mobile/migrating-from-scanpy/dotplot-marker-genes.svg" alt="Cellestial marker gene dotplot example" loading="lazy" />


Violin per group
~~~~~~~~~~~~~~~~

.. tab-set::

   .. tab-item:: Scanpy
      :sync: scanpy

      .. jupyter-execute::

         sc.pl.violin(
             adata,
             keys="CD3D",
             groupby="cell_type_lvl1",
         )

   .. tab-item:: Cellestial
      :sync: cellestial

      .. code-block:: python

         cl.violin(
             data,
             key="CD3D",
             fill="cell_type_lvl1",
         ) + scale_fill_hue()

      .. jupyter-execute::
         :hide-code:

         save_migrating_mobile_svg(
             cl.violin(
                 data,
                 key="CD3D",
                 fill="cell_type_lvl1",
             ) + scale_fill_hue(),
             "violin-per-group.svg",
         )

      .. raw:: html

         <img class="mobile-plot" src="_static/mobile/migrating-from-scanpy/violin-per-group.svg" alt="Cellestial violin per group example" loading="lazy" />

Cellestial adds significance brackets through a separate layer, which has no
direct equivalent in scanpy:

.. code-block:: python

   (
      cl.violin(data, key="CD3D", fill="cell_type_lvl1", threshold=0.1)
      + scale_fill_hue()
      + cl.bracket(
         y_padding=0.2,
         label="pvalue",
         comparisons=[
            ("Lymphocytes", "Monocytes"),
            ("Monocytes", "B Cells"),
         ],
      )
   )

.. jupyter-execute::
   :hide-code:

   save_migrating_mobile_svg(
      (
         cl.violin(data, key="CD3D", fill="cell_type_lvl1", threshold=0.1)
         + scale_fill_hue()
         + cl.bracket(
            y_padding=0.2,
            label="pvalue",
            comparisons=[
               ("Lymphocytes", "Monocytes"),
               ("Monocytes", "B Cells"),
            ],
         )
      ),
      "violin-brackets.svg",
   )

.. raw:: html

   <img class="mobile-plot" src="_static/mobile/migrating-from-scanpy/violin-brackets.svg" alt="Cellestial violin with significance brackets example" loading="lazy" />


Spatial overlay
~~~~~~~~~~~~~~~

.. tab-set::

   .. tab-item:: Scanpy
      :sync: scanpy

      .. jupyter-execute::

         sc.pl.spatial(
             spatial_adata,
             color="clusters",
         )

   .. tab-item:: Cellestial
      :sync: cellestial

      .. code-block:: python

         cl.spatial(
             spatial_data,
             key="clusters",
         )

      .. jupyter-execute::
         :hide-code:

         save_migrating_mobile_svg(
             cl.spatial(
                 spatial_data,
                 key="clusters",
             ),
             "spatial-overlay.svg",
         )

      .. raw:: html

         <img class="mobile-plot" src="_static/mobile/migrating-from-scanpy/spatial-overlay.svg" alt="Cellestial spatial overlay example" loading="lazy" />


Saving plots
~~~~~~~~~~~~

.. tab-set::

   .. tab-item:: Scanpy
      :sync: scanpy

      .. code-block:: python

         sc.pl.umap(
             adata,
             color="leiden",
             save="_leiden.png",
         )

   .. tab-item:: Cellestial
      :sync: cellestial

      .. code-block:: python

         plot = cl.umap(data, key="leiden")
         cl.save(plot, "umap_leiden.png")


Missing Scanpy Plot Mappings
----------------------------

Trajectory-specific scanpy helpers, such as ``sc.pl.paga``, do not have a
one-to-one replacement yet.

Where To Next
-------------

- :doc:`quickstart` for a guided tour of the API.
- :doc:`API` for the full function reference.
- :doc:`features` for a deeper look at each plot family.
