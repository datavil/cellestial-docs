Performance & Scalability
=========================

**Cellestial** builds a `polars.DataFrame` from the single-cell data type (e.g. `AnnData`) to be passed into `ggplot()`, either directly or after necessary processing. 
The process of building the DataFrame mostly avoids using unnecessary columns allowing minimal memory usage and scalability. 
Leveraging the *blazing fast* nature of `Polars <https://pola.rs/>`_, **Cellestial** ensures performance.


Plotting, the core step, is handled by `ggrust <https://ggrust.datavil.org/>`_, which renders in Rust and is fast and scalable.

.. raw:: html
   :file: _static/performance.svg

For ``cl.umap(data, "sample")`` on the bone marrow dataset, the frame keeps 8 of the
object's columns: the barcode, the key and two dimensions of each embedding. The 23,427
genes stay where they are.


Example: 2 million cells
------------------------

**2.1 million cells, a 29 GB file, drawn in 1 second by cell class and 2.6 seconds by gene,
with under 1 GB of memory.**

A `human brain atlas <https://datasets.cellxgene.cziscience.com/8d318e76-02b2-470a-9d02-05c02cbab38a.h5ad>`_
with 2,092,520 nuclei and 17,266 genes. With
`cytoplex <https://github.com/datavil/cytoplex>`_ it never has to fit in memory: a plot
reads only the columns it needs.

.. grid:: 1 1 2 2
   :gutter: 3

   .. grid-item::

      .. figure:: _static/gallery/umap-brain.webp
         :width: 100%
         :class: dark-light
         :figclass: cl-figure

         Cell classes: 1 second, 0.9 GB of memory.

   .. grid-item::

      .. figure:: _static/umap-brain-gene.webp
         :width: 100%
         :class: dark-light
         :figclass: cl-figure

         The gene AQP4: 2.6 seconds, 0.9 GB of memory.

.. code-block:: python

   import cellestial as cl
   import cytoplex as cp
   import h5py

   # once: convert the file to a store that is fast to read
   cp.convert("brain.h5ad", "brain.cpx", layer="log1p")

   with h5py.File("brain.h5ad") as file:
       umap = file["obsm/X_umap"][:]
   atlas = cp.scan("brain.cpx").with_default_layer("log1p").with_embedding("X_umap", umap)

   cl.umap(atlas, "class", axis_type="arrow", tooltips="none")
   cl.umap(atlas, "ENSG00000171885", axis_type="arrow", tooltips="none")  # AQP4

The times cover building and drawing the plot, with the peak memory of the whole Python
process, on an Apple M4 Pro with 24 GB. Converting is not included, and the file had been
read before, so a first read from disk takes longer.

Without converting, ``cp.scan("brain.h5ad", layer="log1p")`` works too. The plot of the cell
classes then takes 6 seconds.
