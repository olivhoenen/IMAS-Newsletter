---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #10
date: December 2025
output:
  pdf_document:
    latex_engine: pdflatex
header-includes:
  - \usepackage{tcolorbox}
  - \newtcolorbox{myquote}{colback=lime!5!white, colframe=lime!75!black}
  - \renewenvironment{quote}{\begin{myquote}}{\end{myquote}}
  - \usepackage{hyperref}
  - \hypersetup{colorlinks=true, pdfborderstyle={/S/U/W 1} }
colorlinks: true
urlcolor: magenta
---


# Introduction


This tenth IMAS newsletter is provided in addition to information available on the [Confluence pages](https://imas.iter.org) and announcements on [Slack](https://imasusers.slack.com). You can find all previous newsletters [here](https://confluence.iter.org/display/IMP/IMAS+Newsletter).

This newsletter is long overdue and is somewhat longer than usual, as it covers activities and new releases since May. It follows and complements the recent [ITER newsline article](https://www.iter.org/node/20687/release-imas-infrastructure-and-physics-models-open-source) announcing the release of IMAS as open source, including both its software infrastructure and its first physics applications.

As we continue our commitment to open source software and open access to information and data in the years to come, this will be our last newsletter in its current format, sent to IMAS users who are also ITER account holders. The next newsletter, in 2026, will have a fully open subscription mechanism and will be hosted publicly, so all IMAS users, developers, and contributors can stay in touch.

Along with our season's greetings, we would like to thank all past, present, and future contributors to IMAS!


# New open source releases on GitHub

> **JIRA and Bitbucket**: As previously announced, we are discontinuing the use of JIRA and Bitbucket for issue tracking and code repositories following the migration to publicly accessible GitHub repositories. Bitbucket repositories will remain available as read-only and will no longer be updated (unless duly justified). The JIRA component will be archived, and the remaining trackers will be closed once all issues have been addressed or are no longer relevant.


## IMAS-Data-Dictionary
_The IMAS-Data-Dictionary is the XML representation of all Interface Data Structures (IDSs) that comprise the IMAS data model. It comes with its helper Python module for easy install and exploration. It is the most important and only mandatory part of the IMAS infrastructure._

Version [4.1.0](https://github.com/iterorganization/IMAS-Data-Dictionary/releases/tag/4.1.0) (or DD) was released in November, together with its [documentation](https://imas-data-dictionary.readthedocs.io/en/4.1.0/) and its [package on PyPI](https://pypi.org/project/imas-data-dictionary/4.1.0/) for easy installation. It fixes a few missing changes from 4.0.0, introduces two new IDSs (`balance_of_plant` and `breeding_blanket`) and several requested quantities in various IDSs. It also introduces the following changes in IDSs that are in alpha lifecycle:

- Removal of the `dataset_description` IDS (several of its fields are now included in the `summary` IDS)
- Restructuring of the `ec_launchers` IDS (added `mirror` structure and removed `beam/mode`)
- Restructuring of the `bolometer` IDS (added `camera` structure and removed `channel`)
- Restructuring of the `camera_ir` IDS (added `channel` structure and removed `calibration`, `frame`, and `name`)

You can find the [full set of changes between 4.0.0 and 4.1.0](https://imas-data-dictionary.readthedocs.io/en/4.1.0/generated/changelog/ids_changes/4.0.0.html) in the documentation.

> **Identifiers**: For standardization and consistency, a few identifiers have changed their names (e.g., `He_4` becomes `4He` in [materials_identifier](https://imas-data-dictionary.readthedocs.io/en/4.1.0/generated/identifier/materials_identifier.html)). To avoid introducing backward incompatibilities, a new `alias` attribute was introduced, allowing codes that use the old name to continue working if they use a data access library that can handle the alias (version >= 5.5 for IMAS-Fortran, IMAS-Cpp, IMAS-Matlab, IMAS-Java, and version >= 2.1 of IMAS-Python).

### IMAS-Data-Dictionaries

A new repository called [IMAS-Data-Dictionaries](https://github.com/iterorganization/IMAS-Data-Dictionaries) was created to hold the XML description of all recent versions of the Data Dictionary (starting from 3.22.0). This repository is automatically updated upon new tagged releases of IMAS-Data-Dictionary, and a Python package [`imas-data-dictionaries`](https://pypi.org/project/imas-data-dictionaries/4.1.0/) is published on PyPI. This package can serve as a dependency for IMAS-Python or similar libraries that can parse the DD XML at runtime.

## IMAS-Core
_The IMAS-Core library (previously al-core or lowlevel of the access-layer) is the common layer that abstracts details of data storage on disk for the end-user data access IMAS libraries. It's written in C++, does not depend on the Data Dictionary, and includes various backends for file-based, memory, or network-based storage._

The source code for IMAS-Core is now available under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license at [https://github.com/iterorganization/IMAS-Core](https://github.com/iterorganization/IMAS-Core). The last version [5.5.3](https://github.com/iterorganization/IMAS-Core/releases/tag/5.5.3) was released in December and contains the following improvements compared to 5.4:

- Improved the UDA backend
  - Implemented the `get_occurrences` API to enable the [list_all_occurrences](https://imas-python.readthedocs.io/en/stable/generated/imas.db_entry.DBEntry.html#imas.db_entry.DBEntry.list_all_occurrences) high-level functions (requires [UDA-Plugins](https://github.com/iterorganization/UDA-Plugins) >= 1.6)
  - Support for complex numbers (requires [UDA-Plugins >=1.7](https://github.com/iterorganization/UDA-Plugins/releases/tag/1.7.0) and [UDA >=2.9](https://github.com/ukaea/UDA))
  - Added a new `fetch` option to make a local copy of the pulse file to speed up remote data access when reading entire IDS and fixed the `nocache` option to enable [lazy loading](https://imas-python.readthedocs.io/en/stable/lazy_loading.html#lazy-loading) and speed up remote access when reading only a few fields from an IDS. Details of UDA backend query options are described [here](https://imas-core.readthedocs.io/en/latest/user_guide/backends_guide.html#query-keys-specific-for-the-uda-backend)
- Compatibility with NumPy 2.x
- Performance improvements for the HDF5 backend
- Various bug fixes in MDSplus, HDF5, and memory backends
- Separated the [documentation](https://imas-core.readthedocs.io/en/latest/) from the high-level interfaces

> **Distribution package**: Each new tag triggers the build of Python distribution packages and their publication on PyPI at [imas-core](https://pypi.org/project/imas-core/). The GitHub actions workflow currently targets Python 3.10 to 3.13, both on Linux with HDF5 and UDA backends and on Windows with HDF5 backend.

## IMAS-Python
_IMAS-Python is a pure Python library to handle arbitrarily nested data structures. It is designed for interacting with Interface Data Structures (IDSs) as defined by the Integrated Modelling & Analysis Suite (IMAS) Data Model._

Version [2.1.0](https://github.com/iterorganization/IMAS-Python/releases/tag/2.1.0-post1) was released in December, together with its [documentation](https://imas-python.readthedocs.io/en/stable/) and [PyPI package](https://pypi.org/project/imas-python/2.1.0.post1/). It brings the following:

- Added dependency on `imas_core` to support HDF5 and UDA backends, and `imas_data_dictionaries` to simplify the [upgrade](https://imas-python.readthedocs.io/en/stable/multi-dd.html#data-dictionary-definitions) to the newest DD releases
- Improved DD3→DD4 [version conversion](https://imas-python.readthedocs.io/en/stable/multi-dd.html#supported-conversions), which now needs to be done explicitly for safety reasons (an exception is thrown otherwise)
  - Converted `identifier+name` constructs (ill-defined) into `name+description` (assuming that identifier was the short key)
  - Converted equilibrium's `boundary_separatrix` into `contour_tree`
  - Converted missed sign changes
- Improved integration of the UDA backend; when using lazy loading with it, you should pass the `cache_mode=none` query option in the URI ([details](https://imas-python.readthedocs.io/en/stable/lazy_loading.html#caveats-of-lazy-loaded-idss))
- Improved [`imas process-db-analysis`](https://imas-python.readthedocs.io/en/stable/cli.html#imas-python-data-entry-analysis)
- Handled alias for [identifiers](https://imas-python.readthedocs.io/en/stable/identifiers.html#identifiers)
- Compatibility with netCDF<1.7 and numpy 2

## IMAS-ParaView
_IMAS-ParaView is a tool to convert different types of complex IMAS data, such as GGDs (Generalized Grid Descriptions), to VTK formats. This is complemented by a number of ParaView plugins that can visualize both GGD and non-GGD IDS data in ParaView._

[IMAS-ParaView](https://github.com/iterorganization/IMAS-Paraview) (previously known as GGD-VTK) was publicly released on GitHub under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license. This plugin for ParaView can be easily installed from [PyPI](https://pypi.org/project/imas-paraview/) and its [documentation](https://imas-paraview.readthedocs.io/en/stable) contains examples and training material. The latest version 2.2 was [released](https://github.com/iterorganization/IMAS-ParaView/releases) in November and contains the following improvements compared to 1.0:

- Implemented new ParaView plugins:
  - The [2D Profiles Reader](https://imas-paraview.readthedocs.io/en/latest/profiles_2d_reader.html) allows loading profiles defined on a `profiles_2d` grid in an IDS
  - The [1D Profiles Mapper](https://imas-paraview.readthedocs.io/en/latest/1d_profiles_mapper.html) is a ParaView filter plugin designed to map 1D profiles onto a 2D flux grid, allowing the combination of core and edge data
- Improved the user interface, adding a dropdown menu to select a specific parent structure that contains a GGD grid (useful for JOREK data, where multiple GGD grids are defined inside the wall IDS: the vacuum vessel is in `description_ggd[0]` and the first wall is in `description_ggd[1]`)
- Implemented caching for GGD grids to improve loading times if the same grid is reused for multiple time steps
- Added support for `plasma_profiles`, `plasma_sources`, and `plasma_transport` IDSs
- Added support for IDSs stored with heterogeneous time bases (`homogeneous_time==0`)
- Implemented several bug fixes and quality-of-life improvements

![Wall GGD grid, divertor, first wall and 2D profile of a poloidal flux field in ParaView.](imas_paraview_2d_profiles.png){width=400px}

## IMAS-Validator
_IMAS-Validator is a small command line tool that helps check the validity of IDS data against a set of extendable generic and case-specific rules._

[IMAS-Validator](https://github.com/iterorganization/IMAS-Validator) was publicly released on GitHub under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license. Its package and documentation are available respectively on [PyPI](https://pypi.org/project/imas-validator/) and [Read the Docs](https://imas-validator.readthedocs.io/en/stable/).

## SimDB & Dashboard
_A set of tools to help manage simulations in IMAS. SimDB includes both a backend server, which stores simulation data and metadata for querying, and a command-line client for users to ingest new simulations and perform queries. The SimDB-Dashboard is a web application frontend that allows users to find and compare simulations registered on the server._

[SimDB](https://github.com/iterorganization/SimDB) and its [Dashboard](https://github.com/iterorganization/SimDB-Dashboard) have been publicly released on GitHub under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license. Both services were deployed at ITER in October ([simdb.iter.org](https://simdb.iter.org)), making SimDB the main system for tracking ITER scenarios in IMAS. The latest SimDB release (0.14) includes the following changes compared to 0.11:

- Published [documentation](https://simdb.readthedocs.io/en/stable/) and the Python package for the [CLI client](https://pypi.org/project/imas-simdb/) on PyPI.
- Updated the [manifest file format](https://simdb.readthedocs.io/en/stable/tutorial.html#manifest-structure-guidelines) to version 2 (**not compatible with v1**).
- Improved metadata and simulation data upload to the server (compression, chunking).
- Extracted metadata only from the `summary` IDS (removed redundant `_summary_` prefix in the path).
- Added support for server-side validation using IMAS-Validator.
- Enabled client metadata extraction with IMAS-Python.

> **Metadata version:** When extracting metadata automatically from the `summary` IDS, SimDB converts their definition to use Data Dictionary version 4 (DD >= 4.1), benefiting from recent additions such as a free-form [description](https://imas-data-dictionary.readthedocs.io/en/latest/generated/ids/summary.html#summary-description), a section for [simulation](https://imas-data-dictionary.readthedocs.io/en/latest/generated/ids/summary.html#summary-simulation) (from the now-obsolete `dataset_description` IDS), and a new plasma [composition](https://imas-data-dictionary.readthedocs.io/en/latest/generated/ids/summary.html#summary-composition) structure. This improves comparison of key parameters in the metadata database, but does not affect the simulation data, which are kept in their original version.

The SimDB-Dashboard was also improved (v0.8) with:

- A new list of default queries (removing legacy shot/run and enabling UUID/alias lookup when this information is obtained from a [publication](https://iopscience.iop.org/article/10.1088/1361-6587/add9c9)).
- Improved display of array values and graphs with Plotly.
- Enhanced UI with tooltips and more concise formatting, plus added links.

![Updated SimDB Dashboard interface.](simdb0.8.png){width=650px}

## Waveform-Editor
_The Waveform-Editor is a Python tool for creating and managing 1D time-dependent waveforms._

The [Waveform-Editor](https://github.com/iterorganization/Waveform-Editor) is a new Python tool designed to simplify the creation, management, and visualization of 1D time-dependent data (waveforms). These waveforms are configured using human-readable "tendencies" (such as linear ramps or sine waves). The tool provides a browser-based graphical user interface (GUI) for interactively handling waveform configurations. Waveform configurations can be exported to IDSs from the GUI, as well as through a command-line interface or a persistent MUSCLE3 actor.

Version 0.3 of the [Waveform-Editor](https://github.com/iterorganization/Waveform-Editor/releases) was released in October. A key component of this release is the Plasma Shape Editor, which provides an interactive interface for running the [NICE](https://gitlab.inria.fr/blfauger/nice) equilibrium solver. It allows users to design and analyze plasma equilibria by:

- Specifying a desired shape to find the necessary coil currents (Inverse Mode)
- Providing coil currents to calculate the resulting plasma shape (Direct Mode)

Below is the Graphical User Interfaces of the Waveform-Editor (left) and the Plasma Share Editor (right).
![The GUI of Waveform-Editor.](waveform_editor.png){height=170px}
![The Plasma Shape Editor.](plasma_shape_editor.png){height=170px}

Installation instructions, usage documentation, and API details for the Waveform-Editor can be found [here](https://waveform-editor.readthedocs.io/en/latest/). Training on how to use the Waveform-Editor and Plasma Shape Editor was prepared as part of the PDS week and is available in the [documentation](https://waveform-editor.readthedocs.io/en/latest/training/training.html).



## IMAS-MUSCLE3
_IMAS-MUSCLE3 is a repository containing helper actors for working with IMAS data in a MUSCLE3 coupled simulation._

With [MUSCLE3](https://muscle3.readthedocs.io/en/latest/), you can connect multiple simulation models together into a multiscale simulation. The [IMAS-MUSCLE3](https://github.com/iterorganization/IMAS-MUSCLE3) repository contains configurations for MUSCLE3 actors that work with IMAS IDSs. The following actors are provided:

- **Data source actor:** Loads IDS time slices from a data entry.
- **Data sink actor:** Saves IDS time slices to a data entry.
- **Accumulator (buffer) actor:** Aggregates multiple incoming IDS time slices and sends out a single IDS containing multiple time slices.
- **Validator actor:** Performs validation checks on data using the [IMAS-Validator](https://github.com/iterorganization/IMAS-Validator) tool.
- **Visualization actor:** Performs web-based visualization of IMAS data live during simulation execution, allowing users to create interactive dashboards in a specified Python script.

Training on how to use the visualization and other actors is available in the [documentation](https://imas-muscle3.readthedocs.io/en/latest/training.html). 
This training was held in relation to the PDS application, but all these actors are generic and can be used in other MUSCLE3 applications.


## IDStools
_IDStools is a heterogeneous collection of Python scripts, modules, and functions contributed by the community. Some tools are generic (e.g. apply to any IDS like `idscp`, `idsdiff`), while others are use-case specific (e.g. focusing on a specific IDS or group of IDSs like `plotequilibrium` or `plotmachinedescription`). They help users explore and manipulate IMAS databases, data-entries, and IDSs._

[IDStools](https://github.com/iterorganization/IDStools) was publicly released on GitHub under the LGPL license. Its package and documentation are available on [PyPI](https://pypi.org/project/imas-idstools/) and [Read the Docs](https://imas-idstools.readthedocs.io/en/stable/). Compared to version 2.1, the latest tag 2.4 brings several bug fixes and the following changes:


- Improved [`plotequicomp`](https://imas-idstools.readthedocs.io/en/stable/plotequicomp.html) script to compare equilibrium from two pulses
- Added tests based on open-access [machine description](https://zenodo.org/records/15525525) and [scenario data](https://zenodo.org/records/17062700) stored on Zenodo
- Rendered thickness for TF coils, interactive legends, and new `magnetics` and `pf_passive` plots in [`plotmachinedescription`](https://imas-idstools.readthedocs.io/en/stable/plotmachinedescription.html);
- [`eqdsk2ids`](https://imas-idstools.readthedocs.io/en/stable/eqdsk2ids.html) now maps time, and can convert a list of geqdsk files into a time-dependent equilibrium IDS
- [`idsprint`](https://imas-idstools.readthedocs.io/en/stable/idsprint.html) has a new `--depth` option to control verbosity
- [`idsquery`](https://imas-idstools.readthedocs.io/en/stable/idsquery.html) allows for mathematical expressions
- New `--rc` option in all plot scripts to control look & feel (e.g. `linewidth`);
- Improved Data Dictionary 4 support


# Ongoing efforts 

## iWrap
_iWrap is a Python tool that generates standardized IMAS actors around physics codes written in C++, Fortran, Java, or Python. Its lightweight GUI facilitates the description of physics code requirements by developers, and its modular design based on plugins allows various types of actors to be targeted._

[iWrap](https://github.com/iterorganization/iWrap) was publicly released on GitHub under the LGPL license. The source code is accessible and has been upgraded to use IMAS-Python instead of the legacy AL-Python API. Work is ongoing to prepare a new release, with reintegration of the MUSCLE3 actors plugin, improved packaging, and updated documentation.

## Access Layer library for Fortran, C++, Matlab and Java

All _end-user_ libraries of the IMAS data access layer—[IMAS-Fortran](https://github.com/iterorganization/IMAS-Fortran), [IMAS-Cpp](https://github.com/iterorganization/IMAS-Cpp), [IMAS-Matlab](https://github.com/iterorganization/IMAS-Matlab), and [IMAS-Java](https://github.com/iterorganization/IMAS-Java)— are now publicly accessible on GitHub under the LGPL license. 
Each language-specific API was released in version 5.5 with support for the _identifiers alias_ attribute introduced in Data Dictionary 4.1, as well as a few bug fixes. Documentation will be available in early 2026.

> **Changes in the identifier library:** The IMAS-Fortran library introduced a non-backward compatible change in the API of the identifier library, necessary because the former implementation with derived types conflicted with reserved keywords. Now each identifier module (e.g. `al_coordinate_identifier`) defines:
>
> - A function **`get_index(name)`** returns the identifier's `index` given its `name` (works with both the `name` or any of its `alias`)
> - A function **`get_name(index)`** returns the identifier's `name` given its `index` 
> - A function **`get_description(index)`** returns the identifier's long description given its `index`
> - A subroutine **`set_identifier(identifier_structure, name)`** allocates and sets all three attributes of the identifier given an IDS structure (e.g. `equilibrium%time_slice(1)%profiles_2d(1)%grid_type`) and the `name` of the identifier (e.g. `'rectangular'`)
> When using several identifier modules in the same procedure, you can rename to a local alias, e.g. `use al_material_identifier, only: set_mat_id => set_identifier`

## GGD library
_The Generalized Grid Description (GGD) library is a Fortran library that simplifies the use of `ggd` and `ggd_grid` structures in IDS._

[GGD](https://github.com/iterorganization/GGD) was publicly released on GitHub under the LGPL license.
The latest release (1.14) targets Data Dictionary 4.1 and IMAS-Fortran 5.5 (with its breaking change in the _identifiers_ API).


## HCD workflow
_The Heating & Current-Drive (HCD) workflow is a Python-based application that couples several codes modeling various heating systems and accounts for synergetic effects._

[HCD-WF](https://github.com/iterorganization/HCD-WF) was publicly released on GitHub under the LGPL license. It provides logic and integration for various [supported physics iWrap actors](https://github.com/iterorganization/HCD-WF/blob/develop/hcdworkflow/global_configuration/global_lists.yaml#L42) 
which need to be downloaded and installed separately (source code access depends on each code owner, but most are expected to be available under open source licenses soon). The latest release (2.5) is based on DD 3.42 and iWrap 1.0 (requires [AL-Python](https://git.iter.org/projects/IMAS/repos/al-python/browse)).
Work is ongoing for a version based on IMAS-Python and MUSCLE3.

## DINA-IMAS
_DINA is a sophisticated free-boundary equilibrium evolution code designed to simulate the magnetic equilibrium and poloidal field circuit of tokamak plasmas, consistently with plasma parameter evolution in tokamak scenarios._

The DINA team from the Plasma Simulation Center granted IO permission to release [DINA-IMAS](https://github.com/iterorganization/DINA-IMAS) publicly under the LGPL license to promote collaboration, dissemination, and lower the barrier for development and validation. The Fortran code currently uses DD 3.39 and allows creation of Python actors with iWrap. Work is ongoing to adapt it to DD 3.42 and beyond.

## SOLPS-ITER
_SOLPS is a state-of-the-art edge modeling and scrape-off layer plasma simulation code, made from the coupling of EIRENE and B2.5 codes._

[SOLPS-ITER](https://github.com/iterorganization/SOLPS-ITER) was publicly released on GitHub under the [EUPL](https://interoperable-europe.ec.europa.eu/licence/european-union-public-licence-version-11-eupl), 
together with its dependencies and submodules, available under various licenses with permission from their respective code owners and contributors:

- [B2.5](https://github.com/iterorganization/B2.5) (from IPP under [EUPL](https://interoperable-europe.ec.europa.eu/collection/eupl/eupl-text-eupl-12));
- [EIRENE](https://github.com/iterorganization/EIRENE) (from FZJ under [CC-BY-NC-ND](https://creativecommons.org/licenses/by-nc-nd/4.0/) and the dedicated [EPL](http://www.eirene.de/EPL));
- [CARRE](https://github.com/iterorganization/CARRE), [DivGeo](https://github.com/iterorganization/DivGeo), [MSCL](https://github.com/iterorganization/MSCL), [GR](https://github.com/iterorganization/GR-Software) and [SOLPS-GUI](https://github.com/iterorganization/SOLPS-GUI) (from several contributors under [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html)).

Porting and refining the development workflow to GitHub and other publicly accessible platforms for documentation, supporting data, issues, testing, and packaging is ongoing.


# SDCC news (ITER's Scientific Data and Computing Center)

The SDCC cluster is now fully installed in its definitive location. All partitions have been renamed and are described [here](https://confluence.iter.org/spaces/SDCC/pages/775775314/HPC+Configuration+Partitions). Also note that the users home will have a quota, but each user now has a dedicated and fast storage space under the `/scratch` area, to store the results of simulations. Check the documentation to get more details on the [filesystems](https://confluence.iter.org/spaces/SDCC/pages/406330900/HPC+Filesystem).


# Events and opportunities

## Data-mapping activities

The ability to run the same simulation and analysis software on different devices is the main drive behind IMAS design. 
To reach its full potential, mapping experimental data from various devices into IMAS data format is essential.
To improve collaboration and knowledge sharing between such activities at the various experiments, we have started a new public 
space at [https://github.com/iterorganization/IMAS-Data-Mapping](https://github.com/iterorganization/IMAS-Data-Mapping). This repository centralizes 
information on the status, tools, and contact persons for data mapping in IMAS. 
More than 10 tokamaks are already present with various level of description.
Feel free to create an issue or a pull-request to add information about your device 
and to join our [monthly online meetings](https://github.com/iterorganization/IMAS-Data-Mapping/wiki). 

We are also organizing a first in-person working meeting to bring together key data mapping experts, 
aiming to unify data mapping syntax, share test data for verification, prioritize the data needs from key IMAS applications, 
and share ideas and recipes about data mapping tools. 
This [workshop](https://indico.iter.org/e/imas-data-mapping-2026) will be held from 16 to 20 March 2026 at the ITER Organization.

## Open IMAS data

To foster testing, benchmarking, verification, and validation activities, 
sharing IMAS data is as important as sharing source codes. 
We have started to share some IMAS data (part of the ITER Machine Description and simulation results for a few ITER scenarios) 
on the Zenodo platform under the [CC-BY](https://creativecommons.org/licenses/by/4.0/legalcode) license and using the self-described netCDF format. 
A dedicated _open-imas_ community has been created to group open data for IMAS and make them easier to find: [https://zenodo.org/communities/open-imas/](https://zenodo.org/communities/open-imas/).
Feel free to submit your IMAS data there if you wish to share it openly.


## Past events

### First Pulse Design Simulator (PDS) week 

The first _PDS week_ occurred from 3-7 November. During this week, an initial set of users was selected to test the first version of the ITER PDS and provide constructive feedback. 
Training, testing, and discussion focused on the following components:

- **PDS architecture:** Using IMAS and MUSCLE3, based on self-consistent coupling between the [NICE](https://gitlab.inria.fr/blfauger/nice) free-boundary-equilibrium code and a transport solver (for the latter, the user can choose between [METIS](https://github.com/IRFM/METIS) and [TORAX](https://github.com/google-deepmind/torax))
- **Waveform editor:**
   - Graphical user interface to design and edit 1D waveforms
   - Plasma shape editor to tune the desired plasma shape and run NICE to provide the equivalent PF coil currents for the pulse schedule
- **Live plot actor:** Visualizes the state of a simulation on the fly
- **Waveform-interpolator actor:** Embedded in workflows to determine values at each time step for quantities configured using the waveform editor

Initial feedback was very positive regarding the current status of the tools, and several suggestions for improvements were collected for future versions, following the agile approach for PDS development. 
The next step will be to organize broader training for the PDS and its tools to a larger group of users in early 2026, in preparation for community distribution.

### 17th IMEG meeting

The 17th Integrated Modelling Expert Group gathered at the ITER Organization on 20–22 October. 
More than 15 experts reviewed progress in the IMAS software infrastructure and several plasma simulators developed at the IO, within ITER Members' programs, and in private fusion companies. 
The meeting reiterated the importance of benchmarking (recent IMAS benchmark cases will soon be published as open datasets, encouraging simulator developers to challenge their applications), 
identifying the intended scope for each modeling application and its supporting infrastructure, and avoiding backward-incompatible changes in widely used software. 
The opportunity provided by AI and LLMs to support developers in adapting large codebases after API changes was also discussed.


# Staying in touch

- **Without an ITER account:**
  - You can interact with the IMAS user community on Slack https://imasusers.slack.com (request access https://join.slack.com/t/imasusers/shared_invite/zt-1c25gg4d1-rpiKnfQjIVBTBrAn37x~yA).
  - You can find and watch any of the open-source repositories you are interested in at https://github.com/iterorganization. For each repository, you control the type of activity notifications you receive. We will gradually add more content and pages with extra documentation.

- **With an ITER account:**
  - You can follow and raise issues on JIRA: https://jira.iter.org/projects/IMAS.
  - Read documentation, tutorials, and news on Confluence: https://imas.iter.org.
  - You also have access to the IO's https://git.iter.org repositories and https://ci.iter.org server (subject to a suitable IMAS Collaboration Agreement or https://confluence.iter.org/display/IMP/IMAS+Access+Request).

- **Contributions:**  
  Please contact us at imas-support@iter.org if you want to share contributions to IMAS with the community (user stories, published results, news, and milestones on ongoing developments).





