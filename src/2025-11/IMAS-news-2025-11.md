---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #10
date: November 2025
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

This newsletter is long overdue (initially expected in August)...



# Open source releases on GitHub

> **JIRA and Bitbucket**: from now on, it won't be possible to submit a new tracker for either the [data_dictionary](https://jira.iter.org/issues/?jql=project+%3D+IMAS+AND+component+%3D+%22Data+Dictionary%22) or the [imaspy](https://jira.iter.org/issues/?jql=project%20%3D%20IMAS%20AND%20component%20%3D%20IMASPy) components in JIRA. Existing trackers will remain and be addressed progressively (the implementation is done directly on GitHub) or closed if they are not relevant anymore. The repositories [Data Dictionary](https://git.iter.org/projects/ATTIC/repos/data-dictionary/browse) and [IMASPy](https://git.iter.org/projects/ATTIC/repos/imaspy) on Bitbucket are now read-only and no more development is accepted there. They will be either archived or transformed as mirrors of the GitHub repositories.


## IMAS-Data-Dictionary
_The IMAS-Data-Dictionary is the representation in XML (+ Python module) of all Interface Data Structures (IDSs) that compose the IMAS data model. It is the most important and only mandatory part of the IMAS infrastructure._

Patch for 3.42
4.1

### IMAS-Data-Dictionaries



## IMAS-Python
_IMAS-Python is a pure-python library to handle arbitrarily nested data structures. It is designed for interacting with Interface Data Structures (IDSs) as defined by the Integrated Modelling & Analysis Suite (IMAS) Data Model._

Patches for 2.0



## imas-mcp



## IMAS-ParaView
_IMAS-ParaView is a tool to convert different types of complex IMAS data, such as GGDs (Generalized Grid Descriptions) to VTK formats.
This is complemented by a number of ParaView plugins that can visualise both GGD and non-GGD IDS data in Paraview._

[IMAS-ParaView](https://github.com/iterorganization/IMAS-Paraview) is the successor of [GGD-VTK](https://git.iter.org/projects/IMEX/repos/ggd-vtk). The GGD-VTK repository has been archived and will not allow further development. Version 2.2 of [IMAS-ParaView](https://github.com/iterorganization/IMAS-ParaView/releases) was released in November.

### Updates since version 1.0
- Package was renamed from GGD-VTK to IMAS-ParaView and publicly released on GitHub under an [LGPL](https://www.gnu.org/licenses/lgpl-3.0.en.html) license.
- Implemented two new ParaView plugins:
  - The [*2D Profiles Reader*](https://imas-paraview.readthedocs.io/en/latest/profiles_2d_reader.html) allows loading profiles which are defined on a `profiles_2d` grid in an IDS.
  - The [*1D Profiles Mapper*](https://imas-paraview.readthedocs.io/en/latest/1d_profiles_mapper.html) is a ParaView filter plugin designed to map 1D profiles onto a 2D flux grid.
- Added a dropdown menu to select a specific parent structure that contains a GGD grid. 
This only applies to some IDSs, such as the wall IDS where multiple GGD grids can be defined inside the `description_ggd` array. 
For example, JOREK data stores the vacuum vessel in `description_ggd[0]` and the first wall in `description_ggd[1]`.
- Implemented caching for GGD grids. This improves loading times if the same grid is reused for multiple time steps.
- Added support for `plasma_profiles`, `plasma_sources`, and `plasma_transport` IDSs.
- Added support for IDSs with heterogeneous time modes.
- Several bugfixes and quality-of-life improvements.

![Wall GGD grid, divertor, first wall and 2D profile of a poloidal flux field in ParaView.](imas_paraview_2d_profiles.png){height=205px}

## IMAS-Validator

1.0


## SimDB v0.14.0 & Dashboard v0.8.0 Release
The latest releases of open source SimDB and SimDB-Dashboard, bringing enhanced documentation, improved workflows, and better user experience!

### Key Highlights

• **Open Source** - Both SimDB and Dashboard are now open source on GitHub

• **Complete Documentation Ecosystem** - ReadTheDocs with user guides, tutorials, and API references

• **Enhanced User Experience** - Seamless integration between CLI, Dashboard, and Documentation

• **Improved Workflows** - From simulation creation to remote archiving and verification

### SimDB v0.14.0

• **ReadTheDocs integration** - Comprehensive documentation now hosted at [SimDB ReadTheDocs](https://simdb.readthedocs.io) with versioned docs, search, and multiple formats

• **Improved manifest validation** with detailed error reporting and guidelines

• **Enhanced API v1.2** with improved simulation upload and metadata management

• **Streamlined simulation ingestion** and data management

• **Enhanced Windows platform support** with cross-platform file permission handling

### SimDB-Dashboard v0.8.0

• **Enhanced search** with UUID/alias lookup capability

• **Integrated documentation links** - Direct access to SimDB User Guide and CLI documentation

• **Improved simulation metadata display** and visualization

• **Sortable inputs/outputs** with better URI management

• **Better handling of numpy arrays** and enhanced data visualization with Plotly

### SimDB Workflow

![SimDB Workflow](simdb-workflow.svg)

### Get Started

• **Documentation**: [https://simdb.readthedocs.io](https://simdb.readthedocs.io)

• **Dashboard**: [https://simdb.iter.org/dashboard](https://simdb.iter.org/dashboard)

• **CLI Installation**: `pip install imas-simdb`

• **GitHub - SimDB**: [https://github.com/iterorganization/SimDB](https://github.com/iterorganization/SimDB)

• **GitHub - Dashboard**: [https://github.com/iterorganization/SimDB-Dashboard](https://github.com/iterorganization/SimDB-Dashboard)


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

- Specifying a desired shape to find the necessary coil currents (Inverse Mode).
- Providing coil currents to calculate the resulting plasma shape (Direct Mode).

![The GUI of Waveform-Editor.](waveform_editor.png){height=170px}
![The Plasma Shape Editor.](plasma_shape_editor.png){height=170px}
*The Graphical User Interface of the Waveform-Editor and the Plasma Shape Editor*


The installation instructions, usage documentation, and API of the Waveform-Editor can be found [here](https://waveform-editor.readthedocs.io/en/latest/).  A training on how to use the Waveform-Editor and Plasma Shape Editor was prepared as part of the PDS week, 
and is available from the [documentation](https://waveform-editor.readthedocs.io/en/latest/training/training.html).




## IMAS-MUSCLE3
_IMAS-MUSCLE3 is a repository containing helper actors for working with IMAS data in MUSCLE3._

With [MUSCLE3](https://muscle3.readthedocs.io/en/latest/), you can connect multiple simulation models together into a multiscale simulation. 
The [IMAS-MUSCLE3](https://github.com/iterorganization/IMAS-MUSCLE3) repository contains configurations for MUSCLE3 actors which can 
work with IMAS IDSs. The following actors are provided in this repository:

- Data source actor: Load and send IDS time slices from a DBEntry.
- Data sink actor: Save IDS time slices to a DBEntry.
- Accumulator (buffer) actors: Accumulate multiple incoming IDS time slices and send out a single IDS containing multiple time slices.
- IMAS-Validator actor: Perform validation checks on data, using the [IMAS-Validator](https://github.com/iterorganization/IMAS-Validator) tool.
- Visualization actor: This is an actor for live, web-based visualization of IMAS-data. 
The actor allows users to create their own interactive dashboards
in a specified Python script. A training on how to use the visualization actor was prepared as part of the PDS week, 
and is available from the [documentation](https://imas-muscle3.readthedocs.io/en/latest/training.html).


## iWrap

WIP


## Coming soon...

The following software will be moved to GitHub in the coming weeks:

- IDStools
- IMAS-Core
- WFtools
- HCD-Workflow
- IMAS-Fortran, IMAS-Cpp, IMAS-Matlab, IMAS-Java, ...
- GGD library
- PDS (Pulse Design Simulator)

> **Note about Background Intellectual Property (BIP)**: software like the Access Layer, IDStools and a majority of the physics models adapated to IMAS are based on code developed outside of the ITER Organization, and require permission from the BIP owners before their open-source release. This may delay the change of license and by consequence the move to GitHub for AL-Core, AL-Fortran, AL-Cpp, AL-Matlab, AL-java and IDStools.



# Other IMAS software releases


## Access Layer

### AL-Core 
_The AL-Core repository contains the core (formerly named "lowlevel") parts of the Access Layer library. It does not depend on the Data Dictionary and includes various backends for file-based, memory or network based storage. It is written in C++, requires Boost and contains shared documentation and CMake scripts that support the build and install of the various components and interfaces of the Access Layer._

Version 5.5 of [AL-Core](https://git.iter.org/projects/IMAS/repos/al-core/browse?at=refs%2Ftags%2F5.5.0) was released in ...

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



## IDStools 
_IDStools is a heterogeneous collection of Python scripts, modules and functions contributed by the community. Some tools are generic (e.g. apply to any IDS like `idscp`, `idsdiff`), others are use-case specific (e.g. focusing on a specific IDS or group of IDSs like `plotequilibrium` or `plotmachinedescription`). They may help users to explore and manipulate IMAS databases, data-entries and IDSs._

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


# SDCC news (ITER's Scientific Data and Computing Center)

...

simdb in production
uda under migration to RHEL9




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


