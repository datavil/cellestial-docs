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


Example: 100k cells
-------------------

Using `Human Breast Cancer Single Cell Atlas <https://cellxgene.cziscience.com/collections/9432ae97-4803-4b9f-8f64-2b41e42ad3cb>`_.

.. figure:: _static/breast_cancer_atlas_umap.png
   :width: 100%
   :figclass: cl-figure

   UMAP of the Human Breast Cancer Single Cell Atlas, about 100k cells.