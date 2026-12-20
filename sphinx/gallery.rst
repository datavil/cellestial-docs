Gallery
=======

.. rst-class:: cl-lead

Plots of nine datasets, each with the code that draws it.

Most plots use the defaults, so they look the same in your notebook, where they also
have tooltips and can be zoomed and panned. A few swap the default colors for the
``npg`` palette by adding one scale. Click an image to enlarge it.


Embeddings
----------

.. container:: cl-gallery

   .. gallery-plot:: umap-cell-types
      :title: Cell types, named on the plot
      :data: Bone marrow, 17,041 cells

      import cellestial as cl

      data = cl.datasets.bone_marrow()

      cl.umap(data, "cell_type_lvl1", axis_type="arrow", legend_ondata=True)

   .. gallery-plot:: velocity-stream
      :title: RNA velocity as a stream
      :data: Mouse pancreas, 3,696 cells

      import cellestial as cl

      data = cl.datasets.pancreas()

      (
          cl.umap(data, "clusters", axis_type="arrow", alpha=0.4)
          + cl.stream()
          + cl.ondata_legend(halo_width=1)
      )

   .. gallery-plot:: umap-embryo
      :title: 22 cell types of an embryo
      :data: Mouse embryo, seqFISH, 19,416 cells

      import cellestial as cl
      import squidpy as sq

      data = sq.datasets.seqfish()

      cl.umap(data, "celltype_mapped_refined", axis_type="arrow")

   .. gallery-plot:: tsne-outline
      :title: t-SNE with outlined cells
      :data: PBMC 3k, 2,638 cells

      import cellestial as cl

      data = cl.datasets.pbmc3k()

      cl.tsne(data, "cell_type", axis_type="arrow", outline=True)

   .. gallery-plot:: cluster-outlines
      :title: Two groups circled
      :data: PBMC 3k, 2,638 cells

      import cellestial as cl
      from ggrust import scale_color_npg

      data = cl.datasets.pbmc3k()

      (
          cl.umap(data, "cell_type", axis_type="arrow")
          + scale_color_npg()
          + cl.cluster_outlines(groups=["B cells", "CD14+ Monocytes"])
      )

   .. gallery-plot:: umap-brain
      :title: Two million cells
      :data: Human brain, 2,092,520 nuclei, read with cytoplex
      :raster:

      import cellestial as cl
      import cytoplex as cp
      import h5py

      # https://datasets.cellxgene.cziscience.com/8d318e76-02b2-470a-9d02-05c02cbab38a.h5ad
      with h5py.File("brain.h5ad") as file:
          umap = file["obsm/X_umap"][:]
      atlas = cp.scan("brain.h5ad", layer="log1p").with_embedding("X_umap", umap)

      cl.umap(atlas, "class", axis_type="arrow", tooltips="none")


Expression
----------

.. container:: cl-gallery

   .. gallery-plot:: expression-grid
      :title: Four marker genes side by side
      :data: PBMC 3k, 2,638 cells
      :wide:

      import cellestial as cl
      from ggrust import ggsize

      data = cl.datasets.pbmc3k()

      genes = ["CD3D", "MS4A1", "LYZ", "NKG7"]

      cl.expressions(data, genes, ncol=4, axis_type="arrow") + ggsize(1300, 330)

   .. gallery-plot:: blend
      :title: Two genes in one plot
      :data: Bone marrow, 17,041 cells
      :wide:

      import cellestial as cl
      from ggrust import ggsize

      data = cl.datasets.bone_marrow()

      cl.blend(data, ["CD3D", "NKG7"], axis_type="arrow") + ggsize(1300, 330)

   .. gallery-plot:: expression-brain-section
      :title: Expression on tissue
      :data: Mouse brain, Visium, 2,688 spots

      import cellestial as cl
      import squidpy as sq

      data = sq.datasets.visium_hne_adata()

      cl.spatial(data, "Mbp")

   .. gallery-plot:: embedding-density
      :title: Where the cells gather
      :data: Bone marrow, 17,041 cells

      import cellestial as cl

      data = cl.datasets.bone_marrow()

      cl.embedding_density(data, axis_type="arrow")


Tissue
------

.. container:: cl-gallery

   .. gallery-plot:: spatial-brain
      :title: Clusters of a brain section
      :data: Mouse brain, Visium, 2,688 spots

      import cellestial as cl
      import squidpy as sq
      from ggrust import scale_color_npg

      data = sq.datasets.visium_hne_adata()

      cl.spatial(data, "cluster") + scale_color_npg()

   .. gallery-plot:: spatial-lymph-node
      :title: Clusters of a lymph node
      :data: Human lymph node, Visium, 3,861 spots

      import cellestial as cl

      data = cl.datasets.human_lymph_node()

      cl.spatial(data, "clusters", grayscale=True)

   .. gallery-plot:: spatial-embryo
      :title: Single cells of an embryo
      :data: Mouse embryo, seqFISH, 19,416 cells

      import cellestial as cl
      import squidpy as sq

      data = sq.datasets.seqfish()

      cl.spatial(data, "celltype_mapped_refined", image=False)

   .. gallery-plot:: spatial-tumor
      :title: Cells of a tumor
      :data: Breast cancer, imaging mass cytometry, 4,668 cells

      import cellestial as cl
      import squidpy as sq

      data = sq.datasets.imc()

      cl.spatial(data, "cell type", image=False)


Marker genes
------------

.. container:: cl-gallery

   .. gallery-plot:: dotplot
      :title: Dot plot with gene groups
      :data: PBMC 3k, 2,638 cells

      import cellestial as cl

      data = cl.datasets.pbmc3k()
      genes = {
          "T": ["CD3D", "IL7R", "CD8A"],
          "NK": ["NKG7", "GNLY"],
          "B": ["MS4A1", "CD79A"],
          "Myeloid": ["LYZ", "CD14", "FCGR3A", "FCER1A"],
          "Platelet": ["PPBP"],
      }

      cl.dotplot(data, genes, "cell_type", dendrogram=True)

   .. gallery-plot:: stacked-violin
      :title: Stacked violins
      :data: PBMC 3k, 2,638 cells

      import cellestial as cl

      data = cl.datasets.pbmc3k()
      genes = ["CD3D", "IL7R", "CD8A", "NKG7", "GNLY", "MS4A1", "CD79A", "LYZ", "CD14", "PPBP"]

      cl.stacked_violin(data, genes, "cell_type", dendrogram=True)

   .. gallery-plot:: annotated-heatmap
      :title: Heatmap with annotation tracks
      :data: Bone marrow, 17,041 cells
      :wide:

      import cellestial as cl
      from ggrust import ggsize

      data = cl.datasets.bone_marrow()
      genes = ["CD3D", "IL7R", "NKG7", "GNLY", "MS4A1", "CD79A", "LYZ", "CST3", "HBB", "GYPA"]

      cl.annotated_heatmap(
          data,
          genes,
          group_by="cell_type_lvl1",
          row_annotations=["cell_type_lvl1", "sample", "pct_counts_mt"],
          scale_axis=0,
          max_rows=400,
      ) + ggsize(1100, 560)

   .. gallery-plot:: heatmap
      :title: Every cell in a heatmap
      :data: Bone marrow, 17,041 cells

      import cellestial as cl

      data = cl.datasets.bone_marrow()
      genes = ["CD3D", "IL7R", "NKG7", "GNLY", "MS4A1", "CD79A", "LYZ", "CST3", "HBB", "GYPA"]

      cl.heatmap(
          data,
          genes,
          "cell_type_lvl1",
          scale_axis=0,
          group_bars=True,
          group_lines_color="white",
          dendrogram=True,
      )

   .. gallery-plot:: matrixplot
      :title: Mean expression per cluster
      :data: Human lymph node, Visium, 3,861 spots

      import cellestial as cl

      data = cl.datasets.human_lymph_node()
      genes = ["MS4A1", "CD19", "CXCR5", "CD3D", "CCR7", "IL7R", "MKI67", "BCL6", "MZB1", "COL1A1"]

      cl.matrixplot(data, genes, "clusters", scale_axis=0, dendrogram=True)

   .. gallery-plot:: tracksplot
      :title: Expression tracks
      :data: Bone marrow, 17,041 cells

      import cellestial as cl

      data = cl.datasets.bone_marrow()

      cl.tracksplot(data, ["CD3D", "NKG7", "MS4A1", "LYZ", "CST3", "HBB"], "cell_type_lvl1")

   .. gallery-plot:: volcano
      :title: Genes that set NK cells apart
      :data: PBMC 3k, 2,638 cells

      import cellestial as cl

      data = cl.datasets.pbmc3k()

      cl.volcano(data, "NK cells", group_by="cell_type", rank_genes_kwargs={"use_raw": False})


Distributions and proportions
-----------------------------

.. container:: cl-gallery

   .. gallery-plot:: boxplot-brackets
      :title: Boxplots with significance
      :data: Bone marrow, 17,041 cells

      import cellestial as cl
      from ggrust import scale_fill_npg

      data = cl.datasets.bone_marrow()

      (
          cl.boxplot(data, "CD74", fill="cell_type_lvl1", threshold=0.1)
          + scale_fill_npg()
          + cl.bracket(
              label="stars",
              comparisons=[("B Cells", "Monocytes"), ("Monocytes", "Lymphocytes")],
          )
      )

   .. gallery-plot:: ridge
      :title: Ridges per cell type
      :data: Bone marrow, 17,041 cells

      import cellestial as cl
      from ggrust import scale_fill_npg

      data = cl.datasets.bone_marrow()

      cl.ridge(data, "B2M", "cell_type_lvl1", fill="cell_type_lvl1", alpha=0.7) + scale_fill_npg()

   .. gallery-plot:: violin
      :title: Violins of every cell type
      :data: PBMC 3k, 2,638 cells

      import cellestial as cl
      from ggrust import scale_fill_npg

      data = cl.datasets.pbmc3k()

      cl.violin(data, "CST3", group_by="cell_type", fill="cell_type") + scale_fill_npg()

   .. gallery-plot:: bar-proportions
      :title: Clusters within each cell type
      :data: Bone marrow, 17,041 cells

      import cellestial as cl
      from ggrust import aes

      data = cl.datasets.bone_marrow()

      cl.bar(data, aes(x="cell_type_lvl1", fill="leiden_res_0.50"), position="fill")

   .. gallery-plot:: scatter-quality
      :title: Quality of each cell
      :data: PBMC 3k, 2,638 cells

      import cellestial as cl
      from ggrust import aes

      data = cl.datasets.pbmc3k()

      cl.scatter(data, aes(x="total_counts", y="n_genes_by_counts", color="cell_type"))

   .. gallery-plot:: highest-expressed-genes
      :title: The most expressed genes
      :data: PBMC 3k, 2,638 cells

      import cellestial as cl

      data = cl.datasets.pbmc3k()

      cl.highest_expressed_genes(data, n=15)


RNA and protein
---------------

.. container:: cl-gallery

   .. gallery-plot:: multimodal-umap
      :title: Cell types on a joint embedding
      :data: PBMC CITE-seq, 411 cells

      import cellestial as cl

      data = cl.datasets.pbmc_cite()

      cl.dimensional(data, "celltype", embedding_key="X_wnn_umap", axis_type="arrow")

   .. gallery-plot:: multimodal-violin
      :title: Protein levels per cell type
      :data: PBMC CITE-seq, 411 cells

      import cellestial as cl

      data = cl.datasets.pbmc_cite()

      cl.violin(data, "CD3_TotalSeqB", group_by="celltype", fill="celltype")
