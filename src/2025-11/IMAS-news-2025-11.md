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


This tenth IMAS newsletter comes in addition to information available on the [Confluence pages](https://imas.iter.org) as well as announcements on [Slack](https://imasusers.slack.com). You can find all previous newsletters [here](https://confluence.iter.org/display/IMP/IMAS+Newsletter).

This newsletter is long overdue and is a bit longer than usual as it covers the activities and new releases that have occurred since May. It comes after and in complement of the recent [ITER newsline article](https://www.iter.org/node/20687/release-imas-infrastructure-and-physics-models-open-source) that announced the release of IMAS as open source, with not only its software infrastructure but also its first physics applications. 

As we will continue our commitment towards open source software and open access information and data for the years to come, this will be our last newsletter in its current format, sent to IMAS users who are also ITER account holders. The next one in 2026 will have fully open subscribtion mechanism and will be hosted publicly, so all IMAS users, developers and contributors will be able to stay in touch. 

And with the traditional season's greetings, we would like to thank all past, present and future contributors to IMAS!


# New open source releases on GitHub

> **JIRA and Bitbucket**: as it was previously announced, we usually stop using JIRA and Bitbucket for dealing with issue trackers and code repositories after the move of the codes on publicly accessible Github. Repositories on Bitbucket will remain but be made read access only and not updated anymore (unless dully motivated), and JIRA component will be archived and the remaining trackers will closed once they have been addressed or if they are not relevant anymore.


## IMAS-Data-Dictionary
_The IMAS-Data-Dictionary is the representation in XML (+ Python module) of all Interface Data Structures (IDSs) that compose the IMAS data model. It is the most important and only mandatory part of the IMAS infrastructure._

The version [4.1.0](https://github.com/iterorganization/IMAS-Data-Dictionary/releases/tag/4.1.0) was released in November, together with its [documentation](https://imas-data-dictionary.readthedocs.io/en/4.1.0/) and its [package on PyPI](https://pypi.org/project/imas-data-dictionary/4.1.0/) for easy installation. It fixes a few missing changes from 4.0.0, introduces two new IDSs (`balance_of_plant` and `breeding_blanket`) and several requested quantities in various IDSs. It also introduces the following changes in IDSs that are in alpha lifecycle:

- remove the `dataset_description` IDS (several of its fields are now added into the `summary` IDS);
- restructure the `ec_launchers` IDS (add `mirror` structure and remove `beam/mode`);
- restructure the `bolometer` IDS  (add `camera` structure and remove `channel`);
- restructure the `camera_ir` IDS (add `channel` structure and remove `calibration`, `frame` and `name`).

You can find in the documentation the [full set of changes between 4.0.0 and 4.1.0](https://imas-data-dictionary.readthedocs.io/en/4.1.0/generated/changelog/ids_changes/4.0.0.html).

> **Identifiers**: for standardisation and consistency purpose, a couple of identifiers have changed their name (e.g. `He_4` becomes `4He` in [`material_identifiers`](https://imas-data-dictionary.readthedocs.io/en/4.1.0/generated/identifier/materials_identifier.html)), but to avoid introducing backward incompatibilities, a new `alias` attribute was introduced, allowing codes that use the old name to continue to work, if they use a data access library that can handle the `alias` (version >= 5.5 for IMAS-Fortran, IMAS-Cpp, IMAS-Matlab, IMAS-Java and version >= 2.1 of IMAS-Python).

### IMAS-Data-Dictionaries 

A new repository called [IMAS-Data-Dictionaries](https://github.com/iterorganization/IMAS-Data-Dictionaries) was created to hold the XML description of all recent versions of the Data Dictionary (starting from 3.22.0). This repository is automatically updated upon new tagged releases of IMAS-Data-Dictionary, and a Python package [`imas-data-dictionaries`](https://pypi.org/project/imas-data-dictionaries/4.1.0/) is then published on PyPI. This package can serve as a dependency for IMAS-Python or similar libraries that have the capability to parse the DD XML at runtime. 

## IMAS-Core
_The IMAS-Core library (previously al-core or lowlevel of the access-layer) is the common layer that abstracts details of the storage of data on disk for the end-user data access IMAS libraries. It's written in C++, does not depend on the Data Dictionary and includes various backends for file-based, memory or network based storage._

The source code for IMAS-Core is now available under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license at [https://github.com/iterorganization/IMAS-Core](https://github.com/iterorganization/IMAS-Core). The last version [5.5.3](https://github.com/iterorganization/IMAS-Core/releases/tag/5.5.3) was released in December and contains the following improvements compared to 5.4:

- improve the UDA backend;
   - implements the `get_occurrences` API to enable the [`list_all_occurrences`](https://imas-python.readthedocs.io/en/stable/generated/imas.db_entry.DBEntry.html#imas.db_entry.DBEntry.list_all_occurrences) high-level functions (requires [UDA-Plugins](https://github.com/iterorganization/UDA-Plugins) >= 1.6);
   - support for complex numbers (requires [UDA-Plugins>=1.7](https://github.com/iterorganization/UDA-Plugins/releases/tag/1.7.0) and [UDA>=2.9](https://github.com/ukaea/UDA));
   - add a new `fetch` option to make a local copy of the pulse file to speed-up remote data access when reading entire IDS and fix the `nocache` option to enable [lazy loading](https://imas-python.readthedocs.io/en/stable/lazy_loading.html#lazy-loading) and speed-up remote access when reading remotely only a few fields from an IDS. Details of UDA backends query options are described [here](https://imas-core.readthedocs.io/en/latest/user_guide/backends_guide.html#query-keys-specific-for-the-uda-backend);
- compatibility with NumPy 2.x;
- performance improvements for the HDF5 backend;
- various bug fixes in MDSplus, HDF5 and memory backends;
- separate the [documentation](https://imas-core.readthedocs.io/en/latest/) from from ones of the high-level interfaces.

> **Distribution package**: each new tag triggers the build of Python distribution packages and their publication on PyPI at [https://pypi.org/project/imas-core/](https://pypi.org/project/imas-core/). The GitHub actions workflow currently targets Python 3.10 to 3.13, both on Linux with HDF5 and UDA backends and on Windows with HDF5 backend. 


## IMAS-Python
_IMAS-Python is a pure-python library to handle arbitrarily nested data structures. It is designed for interacting with Interface Data Structures (IDSs) as defined by the Integrated Modelling & Analysis Suite (IMAS) Data Model._

The version [2.1.0](https://github.com/iterorganization/IMAS-Python/releases/tag/2.1.0-post1) was released in December, together with its [documentation](https://imas-python.readthedocs.io/en/stable/) and [package on PyPI](https://pypi.org/project/imas-python/2.1.0.post1/). It brings the following:

- add dependency on `imas_core` to support HDF5 and UDA backends, and `imas_data_dictionaries` to simplify the [upgrade](https://imas-python.readthedocs.io/en/stable/multi-dd.html#data-dictionary-definitions) to newest DD releases;
- improve DD3->DD4 [version conversion](https://imas-python.readthedocs.io/en/stable/multi-dd.html#supported-conversions) which now needs to be done explicitely for safety reason (an exception is thrown otherwise);
   - convert `identifier+name` constructs (ill-defined) into `name+description` (assuming that identifier was the short key);
   - convert equilibrium's `boundary_separatrix` into `contour_tree`; 
   - convert missed sign changes; 
- improve integration of the UDA backend, when using lazy loading with it you shall pass the [`cache_mode=none`](https://imas-python.readthedocs.io/en/stable/lazy_loading.html#caveats-of-lazy-loaded-idss) query option in the URI (a warning is shown otherwise);
- improve [`imas process-db-analysis`](https://imas-python.readthedocs.io/en/stable/cli.html#imas-python-data-entry-analysis);
- handle alias for [identifiers](https://imas-python.readthedocs.io/en/stable/identifiers.html#identifiers);
- compatibility with netCDF<1.7 and numpy 2.



## IMAS-ParaView
_IMAS-ParaView is a tool to convert different types of complex IMAS data, such as GGDs (Generalized Grid Descriptions) to VTK formats.
This is complemented by a number of ParaView plugins that can visualise both GGD and non-GGD IDS data in Paraview._

[IMAS-ParaView](https://github.com/iterorganization/IMAS-Paraview) (previously known as GGD-VTK) was publicly released on GitHub under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license. This plugin for ParaView can be easily installed from [PyPI](https://pypi.org/project/imas-paraview/) and its [documentation](https://imas-paraview.readthedocs.io/en/stable) contains examples and training material. The last version 2.2 was [released](https://github.com/iterorganization/IMAS-ParaView/releases) in November and contains the following improvements compared to 1.0:

- implement new ParaView plugins:
  - the [*2D Profiles Reader*](https://imas-paraview.readthedocs.io/en/latest/profiles_2d_reader.html) allows loading profiles which are defined on a `profiles_2d` grid in an IDS;
  - the [*1D Profiles Mapper*](https://imas-paraview.readthedocs.io/en/latest/1d_profiles_mapper.html) is a ParaView filter plugin designed to map 1D profiles onto a 2D flux grid, allowing to combine core and edge data.
- improve the user interface, adding a dropdown menu to select a specific parent structure that contains a GGD grid (this is useful for instance with JOREK data, where multiple GGD grids are defined inside the wall IDS: the vacuum vessel is in `description_ggd[0]` and the first wall is in `description_ggd[1]`);
- implement caching for GGD grids, to improve loading times if the same grid is reused for multiple time steps;
- add support for `plasma_profiles`, `plasma_sources`, and `plasma_transport` IDSs; 
- add support for IDSs stored with heterogeneous time bases (`homogeneous_time==0`);
- implement several bugfixes and quality-of-life improvements.

![Wall GGD grid, divertor, first wall and 2D profile of a poloidal flux field in ParaView.](imas_paraview_2d_profiles.png){width=400px}



## IMAS-Validator
_IMAS-Validator is a small command line tool that helps checking the validity of IDS data against a set of extendable generic and case specific rules._

[IMAS-Validator](https://github.com/iterorganization/IMAS-Validator) was publicly released on GitHub under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license, its package and documentation are available respectively on [PyPI](https://pypi.org/project/imas-validator/) and on [Read the Docs](https://imas-validator.readthedocs.io/en/stable/). 



## SimDB & Dashboard 
_A set of tools to help managing simulations in IMAS. SimDB has both a backend, to create a server that can hold both simulation data and a database with metadata for querying, and a command line client for the user to ingest new simulations and perform queries. The SimDB-Dashboard is a frontend for the SimDB server, in the form of a web application that allows queries to find and compare simulations registered on the server._

[SimDB](https://github.com/iterorganization/SimDB) and its [Dashboard](https://github.com/iterorganization/SimDB-Dashboard) have been publicly released on Github under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license. Both services have been deployed at ITER in October ([https://simdb.iter.org](https://simdb.iter.org)), making it our main system to keep track of ITER scenarios in IMAS. The last SimDB release 0.14 contain the following changes (compared to 0.11):

- publish the [user documentation](https://simdb.readthedocs.io/en/stable/) on Read the Docs and the Python package for the [CLI client](https://pypi.org/project/imas-simdb/) on PyPI;
- update the [manifest file format](https://simdb.readthedocs.io/en/stable/tutorial.html#manifest-structure-guidelines) to a v2 version (**not compatible with v1**) 
- improve metadata and simulation data push to server (compression, chunking)
- extract metadata from the `summary` IDS only (remove _summary_ prefix in the path as it is redundant)
- support server side validation using IMAS-Validator
- client metadata extraction with IMAS-Python

>**metadata version**: when extracting automatically metadata from the `summary` IDS, SimDB converts their definition to use the Data Dictionary in version 4 (in fact DD>=4.1, to benefit from recent additions such as a free form [`description`](https://imas-data-dictionary.readthedocs.io/en/latest/generated/ids/summary.html#summary-description), a section to give details on the [`simulation`](https://imas-data-dictionary.readthedocs.io/en/latest/generated/ids/summary.html#summary-simulation) which came from the obsoleted `dataset_description` IDS, and a new plasma [composition](https://imas-data-dictionary.readthedocs.io/en/latest/generated/ids/summary.html#summary-composition) structure. This improves comparisons of key parameters in the metadata database, but does not affect the simulation data which are kept in their original version.

The SimDB-Dashboard was also improved (v0.8) with the following:

- new list of default query (removing the legacy shot/run and enabling UUID/alias lookup when this information was obtained from a [publication](https://iopscience.iop.org/article/10.1088/1361-6587/add9c9))
- improve the display of array values and graph with Plotly
- improve UI with tooltips and more concise formatting add links 

![Updated SimDB Dashboard interface.](simdb0.8.png){width=650px}



## Waveform-Editor
_The Waveform-Editor is a Python tool for creating and managing 1D time-dependent waveforms._

The [Waveform-Editor](https://github.com/iterorganization/Waveform-Editor) is a new 
Python tool designed to simplify the creation, management, and visualization of 1D time-dependent data (waveforms).
These waveforms are configured in terms of human-readable "tendencies" (such as linear ramps or sine waves).
The tool provides a browser-based Graphical User Interface (GUI) for interactively handling waveform configurations. 
Waveform configurations can be exported to IDSs from the GUI, as well as through a Command Line Interface or a persistent MUSCLE3 actor.

Version 0.3 of the [Waveform-Editor](https://github.com/iterorganization/Waveform-Editor/releases)
was released in October. A key component of this release is the Plasma Shape Editor. 
This module provides an interactive interface for running the [NICE](https://gitlab.inria.fr/blfauger/nice) 
equilibrium solver. It allows users to design and analyze plasma equilibria by:

- specifying a desired shape to find the necessary coil currents (Inverse Mode);
- providing coil currents to calculate the resulting plasma shape (Direct Mode).

Below is the Graphical User Interfaces of the Waveform-Editor (left) and the Plasma Share Editor (right).
![The GUI of Waveform-Editor.](waveform_editor.png){height=170px}
![The Plasma Shape Editor.](plasma_shape_editor.png){height=170px}

The installation instructions, usage documentation, and API of the Waveform-Editor can be found [here](https://waveform-editor.readthedocs.io/en/latest/).  A training on how to use the Waveform-Editor and Plasma Shape Editor was prepared as part of the PDS week, 
and is available from the [documentation](https://waveform-editor.readthedocs.io/en/latest/training/training.html).



## IMAS-MUSCLE3
_IMAS-MUSCLE3 is a repository containing helper actors for working with IMAS data in a MUSCLE3 coupled simulation._

With [MUSCLE3](https://muscle3.readthedocs.io/en/latest/), you can connect multiple simulation models together into a multiscale simulation. 
The [IMAS-MUSCLE3](https://github.com/iterorganization/IMAS-MUSCLE3) repository contains configurations for MUSCLE3 actors which can 
work with IMAS IDSs. The following actors are provided in this repository:

- a _data source_ actor to load IDS time slices from a data-entry;
- a _data sink_ actor to save IDS time slices to a data-entry;
- a _accumulator_ (buffer) actor to aggregate multiple incoming IDS time slices and send out a single IDS containing multiple time slices;
- a _validator_ actor to perform validation checks on data, using the [IMAS-Validator](https://github.com/iterorganization/IMAS-Validator) tool;
- a _visualization_ actor to perform web-based visualization of IMAS-data live during the execution of the simulation. The actor allows users 
to create their own interactive dashboards in a specified Python script. 

A training on how to use the visualization and other actors is available from the [documentation](https://imas-muscle3.readthedocs.io/en/latest/training.html). 
This training was held in relationship with the PDS application but all these actors are generic and can be used inside a different MUSCLE3 application.


## IDStools
_IDStools is a heterogeneous collection of Python scripts, modules and functions contributed by the community. Some tools are generic (e.g. apply to any IDS like `idscp`, `idsdiff`), others are use-case specific (e.g. focusing on a specific IDS or group of IDSs like `plotequilibrium` or `plotmachinedescription`). They may help users to explore and manipulate IMAS databases, data-entries and IDSs._

[IDStools](https://github.com/iterorganization/IDStools) was publicly released on GitHub under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license, its package and documentation are available respectively on [PyPI](https://pypi.org/project/imas-idstools/) and on [Read the Docs](https://imas-idstools.readthedocs.io/en/stable/). 

Version 2.2 and 2.3 Release

IDStools is open source now and available at https://github.com/iterorganization/IDStools with full documentation at https://imas-idstools.readthedocs.io/en/latest/. It introduces `idsquery`, a powerful tool for extracting and computing data from multiple IDS paths with Python expressions, and enhanced `dbscraper` with NumPy-based filtering (e.g., `--query "np.max(np.abs(x1)) > 5000000"` for complex plasma parameter searches). 
The `plotequicomp` tool now features interactive time sliders, keyboard controls (play/pause), and animation capabilities for visualizing equilibrium evolution.
`eqdsk2ids` equilibrium conversion supports multiple files with custom COCOS conventions.

```bash
dbscraper "summary/global_quantities/ip/value" --query "np.max(np.abs(x1)) > 5000000"
```

```bash
idsquery -u "imas:hdf5?user=public;pulse=134174;run=117;database=ITER;version=3" "core_profiles/profiles_1d(:)/electrons/temperature" --query "np.mean(x1)"
```



# Ongoing effort repositories recently made available on GitHub

## iWrap
_iWrap is a Python tool that generates standardized IMAS actors around physics codes written in C++, Fortran, Java or Python. Its light GUI facilitates the description of the physics codes requirements by the developers, and its modular design based onplugins allows various types of actors to be targeted_

[iWrap](https://github.com/iterorganization/iWrap) was publicly released on GitHub under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license. While the source code is already accessible and was already upgraded to use IMAS-Python instead of the legacy AL-Python API, work is in progress to prepare a new relaese, with re-integration of the Muscle3 actors plugin, improved packaging and updated documentation. 

## Access Layer library for Fortran, C++, Matlab and Java

All _end-users_ library of the IMAS data access layer, i.e [IMAS-Fortran](https://github.com/iterorganization/IMAS-Fortran), [IMAS-Cpp](https://github.com/iterorganization/IMAS-Cpp), [IMAS-Matlab](https://github.com/iterorganization/IMAS-Matlab) and [IMAS-Java](https://github.com/iterorganization/IMAS-Java), are now publicly accessible on GitHub under the [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license. 

Each language-specific API was released in version 5.5 with support for the _identifiers alias_ attribute introduced in the Data Dictionary 4.1, as well as few bugfixes.

>**Changes in the identifier library**: the IMAS-Fortran library introduced a non-backward compatible change in the API of the identifier library, which was necessary as the former implementation with derived types was clashing with reserved keywords. Now each identifier module, e.g. `al_coordinate_identifier`, defines the following:
> 
> - a function **`get_index(name)`** returns the identifier's `index` given its `name` (works with both the `name` of one of the `alias` if they exist)
> - a function **`get_name(index)`** returns the identifier's `name` given its `index` 
> - a function **`get_description(index)`** returns the identifier's long description given its `index`
> - a subroutine **`set_identifier(identifier_structure,name)`** allocate and sets all three attributes of the identifier given an IDS structure (e.g. `equilibrium%time_slice(1)%profiles_2d(1)%grid_type`) and the `name` of the identifier (e.g. `'rectangular'`)
> When using several identifiers modules in the same procedure, you can rename to a local alias, e.g. `use al_material_identifier, only: set_mat_id => set_identifier`





### AL-Fortran
_The AL-Fortran repository contains the Fortran API of the Access Layer. It depends on the Data Dictionary._

Version 5.5 of [AL-Fortran](https://git.iter.org/projects/IMAS/repos/al-fortran/browse?at=refs%2Ftags%2F5.5.0) ...

### AL-Cpp
_The AL-Cpp repository contains the C++ API of the Access Layer. It depends on the Data Dictionary and requires Blitz++._

Version 5.5 of [AL-Cpp](https://git.iter.org/projects/IMAS/repos/al-cpp/browse?at=refs%2Ftags%2F5.5.0) ...

### AL-Python
_The AL-Python repository contains the Python API of the Access Layer. It depends on the Data Dictionary and requires Numpy._

No release, but was tested and works with DD 4.1

> **End-of-life**: this is the finale feature release we foresee for AL-Python. We will stop developing this API further, as it has redundant functionalities and has a much harder to maintain code base compared to [IMAS-Python](https://github.com/iterorganization/IMAS-Python). Developers of applications that use this API are invited to migrate to IMAS-Python instead.

### AL-Matlab
_The AL-Matlab repository contains the Matlab API of the Access Layer. It depends on the Data Dictionary._

Version 5.5 of [AL-Matlab](https://git.iter.org/projects/IMAS/repos/al-matlab/browse?at=refs%2Ftags%2F5.5.0) ...

### AL-Java
_The AL-Java repository contains the Java API of the Access Layer. It depends on the Data Dictionary._

Version 5.5 of [AL-Java](https://git.iter.org/projects/IMAS/repos/al-java/browse?at=refs%2Ftags%2F5.5.0) ...

 

## GGD

## HCD-Workflow

## SOLPS-ITER

## DINA-IMAS






# SDCC news (ITER's Scientific Data and Computing Center)

The SDCC cluster is now fully installed in its definitive location. Note that all the partitions have been renamed and are described [here](https://confluence.iter.org/spaces/SDCC/pages/775775314/HPC+Configuration+Partitions). Also note that the users home will have a quota, but each user now has a dedicated and fast storage space under the `/scratch` area, to store the results of simulations. Check the documentation to get more details on the [filesystems](https://confluence.iter.org/spaces/SDCC/pages/406330900/HPC+Filesystem).



# Events and opportunities

## Data-mapping activities

New public space to exchange info, workshop in March 2026...



## Open data

Zenodo, benchmarks, ...



## Past events

In case you've missed them, here is a quick summary and some resources from past events.

### First PDS week (3-7 Nov. 2025)
In November, the first PDS week occurred, where an initial set of users was selected to test the first version of the ITER PDS and provide constructive feedback. This week was dedicated to test and discuss the following components:
 - **The PDS architecture** (using IMAS and MUSCLE3) based on self-consistent coupling between the NICE free-boundary-equilibrium code and a transport solver (for the latter, the user can choose between METIS and TORAX)
	 - ***Its live plot actor*** to visualize the state of a simulation on the fly
 - **The PDS waveform editor**:
	 - ***The graphical tool to edit 1D waveforms***
	 - ***The plasma shape editor*** to tune the desired plasma shape and run NICE to provide the equivalent PF coil currents to be included in the pulse schedule
	 - ***The waveform-interpolator actor*** to be embedded in workflows to determine the values at each time step of quantities configured beforehand using the waveform editor

The initial feedback was very positive regarding the current status of the tools, and several suggestions for improvements were collected to be taken into account in the next version of the tool, **to follow the agile approach for the PDS development**. The next step will be to organise a broader training for the PDS and its tools to a larger group of users early 2026 in view of its distribution to the community.

### 17th IMEG meeting

...



# Staying in touch

- Without an ITER account: You can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-1c25gg4d1-rpiKnfQjIVBTBrAn37x~yA)).
- With an [ITER account](https://www.iter.org/accountcreation): You can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server. (Subject to being covered by a suitable IMAS Collaboration Agreement or [IMAS Access Request](https://confluence.iter.org/display/IMP/IMAS+Access+Request).)
- Please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) if you want to share contributions to IMAS with the rest of the community (user stories, published results, news and milestones on ongoing developments) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to the targeted release branch when ready.

> **GitHub**: in addition the usual platforms above, you can now watch any of the repositories you are interested in within [https://github.com/iterorganization](https://github.com/iterorganization), and of course for each of them you are in control of the type of activity for which you would like to receive a notification. We will gradually put more content, pages with extra documentation as well as project plans.


