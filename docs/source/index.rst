Welcome to micromechanics' documentation
****************************************

This library allows to read datafiles from different nanoindenters and allows to analyse it by evaluating the hardness and Young's modulus using the Oliver-Pharr method. It also includes functions for frame stiffness and area function calibration as well as a number of plotting functions. Additionally the library allows to read SEM images and optimize them

The library can read directly:

- xls, xlsx files exported by NanoSuite from the vendors MTS, Agilent, Keysight, KLA (XP and G200 indenters)
- hld and txt files from Hysitron
- txt files and zip-files which include all the txt files of the Micromaterials NanoXtreme
- txt files from FischerScope
- Tif images from Zeiss and FEI/ThermoFischer

and HDF5 files in the common format, which converters produce from the raw files of the instruments.

Tip area function, sample Poisson ratio and surface that a converter stores in the HDF5 file are used for the analysis,
see :doc:`tutorialAdvanced`.

Tutorials
=========

Indentation tutorials:

- :doc:`installation`
- :doc:`tutorialBasic`
- :doc:`tutorialAdvanced`
- :doc:`auto_examples/index`

Tif tutorials:

- :doc:`tutorialTif`

.. toctree::
   :maxdepth: 1
   :hidden:

   installation
   tutorialBasic
   tutorialAdvanced
   auto_examples/index
   tutorialTif

Libraries
=========

.. toctree::
   :maxdepth: 1

   nanoindentation
   tip
   tif


Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
