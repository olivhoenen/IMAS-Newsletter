---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #9
date: April 2025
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


This ninth IMAS newsletter comes in addition to information available on the [Confluence pages](https://imas.iter.org) as well as announcements on [Slack](https://imasusers.slack.com). You can find all previous newsletters [here](https://confluence.iter.org/display/IMP/IMAS+Newsletter).

This newsletter marks the beginning of a new era for IMAS, as the ITER Organization has agreed to release software that contains its generated intellectual property (GIP) under open-source licenses. This was regularly requested by many users and collaborators within the ITER Members, in [IAEA Coordinated Research Projects](https://nucleus.iaea.org/sites/ai4atoms/ai4fusion/SitePages/AI4F.aspx) and by the [private fusion sector](https://www.iter.org/node/20687/launch-private-sector-fusion-engagement-project). 

IMAS software under open-source licences will be migrated to GitHub. As IMAS is made of many codes that span from infrastructure tools to physics models and workflows, this migration will take some time and substantial effort: the source code repositories, their documentation and distribution packages will be gradually made openly accessible. You can already find at [https://github.com/iterorganization](https://github.com/iterorganization/) the following repositories: [IMAS-Data-Dictionary](https://github.com/iterorganization/IMAS-Data-Dictionary), [IMAS-Python](https://github.com/iterorganization/IMAS-Python) (formerly known as IMASPy) and [PCSSP](https://github.com/iterorganization/PCSSP). Moving these repositories also means that related issues and requests will also be openly hosted directly on GitHub and not on password protected [JIRA pages](https://jira.iter.org/projects/IMAS/issues).

Finally, please note that many software packages in IMAS are built upon developments containing background intellectual property (BIP) belonging to others. Inquiries have been sent to such BIP owners, asking for their permission to release further modifications to the software under open-source licences. While this may take some time, we are confident that such a process will greatly benefit the fusion community.


# Status of the move to GitHub

> **JIRA and Bitbucket**: from now on, it won't be possible to submit a new tracker for either the [data_dictionary](https://jira.iter.org/issues/?jql=project+%3D+IMAS+AND+component+%3D+%22Data+Dictionary%22) or the [imaspy](https://jira.iter.org/issues/?jql=project%20%3D%20IMAS%20AND%20component%20%3D%20IMASPy) components in JIRA. Existing trackers will remain and be addressed progressively (the implementation is done directly on GitHub) or closed if they are not relevant anymore. The repositories [Data Dictionary](https://git.iter.org/projects/ATTIC/repos/data-dictionary/browse) and [IMASPy](https://git.iter.org/projects/ATTIC/repos/imaspy) on Bitbucket are now read-only and no more development is accepted there. They will be either archived or transformed as mirrors of the GitHub repositories.


## IMAS-Data-Dictionary
_The IMAS-Data-Dictionary is the representation in XML (+ Python module) of all Interface Data Structures (IDSs) that compose the IMAS data model. It is the most important and only mandatory part of the IMAS infrastructure._

When moving the [IMAS-Data-Dictionary](https://github.com/iterorganization/IMAS-Data-Dictionary) repository to GitHub, its structure was slightly changed to better separate schemas' and identifiers' definitions (under Creative Commons [CC-BY-ND](https://creativecommons.org/licenses/by-nd/4.0/) licence) from the rest composed of the Python build and helper modules, as well as the Sphinx documentation (under [L-GPL](https://www.gnu.org/licenses/gpl-3.0.en.html#license-text) licence).

Please become familiar with the new [contributing guidelines](https://github.com/iterorganization/IMAS-Data-Dictionary/blob/develop/CONTRIBUTING.md). In the [discussions](https://github.com/iterorganization/IMAS-Data-Dictionary/discussions) you can find a _Q&A_ section to get help from the community on IDS usage, a _Proposed changes_ section where you can submit improvement ideas, and a _General_ section where you camn discuss any IMAS-related topics. For change requests, improvements and bug reports you can use the [issues](https://github.com/iterorganization/IMAS-Data-Dictionary/issues). You can [_watch_](https://docs.github.com/en/account-and-profile/managing-subscriptions-and-notifications-on-github/setting-up-notifications/configuring-notifications#configuring-your-watch-settings-for-an-individual-repository) the repository to receive notifications (using the _custom_ option you can select what you want to follow, from discussions to issues and pull-requests). 

The latest documentation is automatically created upon pushes to the `develop` branch and is made available on [https://imas-data-dictionary.readthedocs.io/](https://imas-data-dictionary.readthedocs.io/en/latest/). The stable version will also appear there, once the tag `4.1.0` is released. 

A Python distribution package is available under the name ``imas-data-dictionary`` on [pypi](https://pypi.org/project/imas-data-dictionary/) (for tagged releases) and  on [test.pypi](https://test.pypi.org/project/imas-data-dictionary/) (for the latest pre-release based on the `develop` branch).


## IMAS-Python
_IMAS-Python is a pure-python library to handle arbitrarily nested data structures. It is designed for interacting with Interface Data Structures (IDSs) as defined by the Integrated Modelling & Analysis Suite (IMAS) Data Model._

The [IMAS-Python](https://github.com/iterorganization/IMAS-Python) repository corresponds to version 2 of IMASPy. The code is fully under an [L-GPL](https://www.gnu.org/licenses/gpl-3.0.en.html#license-text) license. 

Please become familiar with the new [contributing guidelines](https://github.com/iterorganization/IMAS-Python/blob/develop/CONTRIBUTING.md). For change requests, improvements and bug reports you can use the [issues](https://github.com/iterorganization/IMAS-Data-Dictionary/issues). 

The documentation is available on [https://imas-python.readthedocs.io/](https://imas-python.readthedocs.io/en/stable/), and the distribution package is available on [pypi](https://pypi.org/project/imas-python/) (for tagged releases) and on [test.pypi](https://test.pypi.org/project/imas-python/) (for pre-releases based on the ``develop`` branch).

### Release 2.0

Version 2.0 of IMAS-Python was released in March. Besides the renaming of the Python package name from ``imaspy`` to ``imas``, it introduces the following features and improvements:

- Adds [``imas.util.to_xarray()``](https://imas-python.readthedocs.io/en/stable/generated/imas.util.to_xarray.html#imas.util.to_xarray) to convert a full IDS or only specific paths therein to an Xarray Dataset. See the [documentation](https://imas-python.readthedocs.io/en/stable/netcdf.html#convert-imas-python-idss-directly-to-xarray-datasets) for more details.
- Adds [``DBEntry.get_sample()``](https://imas-python.readthedocs.io/en/stable/generated/imas.db_entry.DBEntry.html#imas.db_entry.DBEntry.get_sample) to read a given range/stride/list of time slices (requires AL-Core>=5.4).
- Implements automatic DD version conversion on [``DBEntry.get()``](https://imas-python.readthedocs.io/en/stable/generated/imas.db_entry.DBEntry.html#imas.db_entry.DBEntry.get) (conversion during [``DBEntry.put()``](https://imas-python.readthedocs.io/en/stable/generated/imas.db_entry.DBEntry.html#imas.db_entry.DBEntry.put) is not supported as this is rarely needed and easily worked around).
- Enables lazy loading when reading data from a netCDF file.
- Minor performance improvement loading data from a netCDF file.
- Replaces versioneer by setuptools-scm to determine the version of the code.
- Uses ``saxonche`` instead of the JAR for XSL transforms (when building versions of the DD).
- Updates to the README, CONTRIBUTING guidelines and documentation after making the code open access.

> **Backward compatibility note**: the package was renamed from ``imaspy`` to ``imas``, hence the bump in major version. We don't intend to maintain the code-generated python interface of the Access Layer (AL-Python) or to release it on GitHub. In platforms where both IMAS-Python and AL-Python are installed, the installs shall be marked as conflicting with each other (e.g. on SDCC via environment modules).



## PCSSP
_The ITER Plasma Control System Simulation Platform (PCSSP) standardizes modelling in Simulink, and provides standardized methods for the design and assessment of modules and models for plasma control._

The Plasma Control System Simulation Platform ([PCSSP](https://github.com/iterorganization/PCSSP)) was released as open-source under an [L-GPL](https://www.gnu.org/licenses/gpl-3.0.en.html#license-text) license. This major release incorporates an overhaul in the underlying backend to better support growing developer teams and growing model complexity. This overhaul was made possible by incorporating the Swiss Simulink Control System Development and Deployment Suite ([SCDDS](https://gitlab.epfl.ch/spc/scdds/scdds-core)). 

![](pcssp_power_supplies.png){height=250px}

PCSSP modules are now fully standalone, allowing collaboration with fewer merge conflicts and almost trivial co-simulation via the MUSCLE3-based persistent-actor framework. Deployment on real-time target hardware via C++ code generation is supported using the Simulink Embedded Coder. The move to open-source enabled the exploitation of Sphinx and readthedocs which now [auto-documents the API](https://pcssp.readthedocs.io/en/latest/) for developers. GitHub runners allow parallel testing of the PCSSP on multiple platforms, all maintained by The Mathworks and GitHub, assisting the PCSSP release cycle.


## Coming soon...

The following software will be moved to GitHub in the coming weeks:

- IDS-Validator and GGD-VTK already depend on the IMAS-Python API, so they are ready for migration to the open platform (they will be limited to reading IDSs from netCDF files unless you have a local install of AL-Core, see the note below);
- The SimDB client must first be adapted to use the IMAS-Python API instead of the legacy AL-Python one.

> **Note about Background Intellectual Property (BIP)**: software like the Access Layer, IDStools and a majority of the physics models adapated to IMAS are based on code developed outside of the ITER Organization, and require permission from the BIP owners before their open-source release. This may delay the change of license and by consequence the move to GitHub for AL-Core, AL-Fortran, AL-Cpp, AL-Matlab, AL-java and IDStools.



# Other IMAS software releases


## Access Layer

### AL-Core 
_The AL-Core repository contains the core (formerly named "lowlevel") parts of the Access Layer library. It does not depend on the Data Dictionary and includes various backends for file-based, memory or network based storage. It is written in C++, requires Boost and contains shared documentation and CMake scripts that support the build and install of the various components and interfaces of the Access Layer._

Version 5.4 of [AL-Core](https://git.iter.org/projects/IMAS/repos/al-core/browse?at=refs%2Ftags%2F5.4.3) was released in December. It introduces a new functionality called ``beginTimeRangeOperation`` in the core API as well as in the HDF5 and UDA backends (MDSplus support is work in progress) which allows for a more efficient retrieval of the data over a given time range or stride. This functionality is exposed to the end-user via a ``get_sample`` function in each high-level APIs. 
It also fixes a few bugs in the backends (HDF5, UDA) and supports the change of layout for identifiers in IMAS-Data-Dictionary>4.0.

### AL-Fortran
_The AL-Fortran repository contains the Fortran API of the Access Layer. It depends on the Data Dictionary._

Version 5.4 of [AL-Fortran](https://git.iter.org/projects/IMAS/repos/al-fortran/browse?at=refs%2Ftags%2F5.4.0) was released in December. It adds the routine [``ids_get_sample``](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/5.4/api_ids.html#f/_/ids_get_sample) to the Fortran API.

### AL-Cpp
_The AL-Cpp repository contains the C++ API of the Access Layer. It depends on the Data Dictionary and requires Blitz++._

Version 5.4 of [AL-Cpp](https://git.iter.org/projects/IMAS/repos/al-cpp/browse?at=refs%2Ftags%2F5.4.0) was released in December. It adds the function [``getSample``](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/cpp/5.4/api_ids.html#_CPPv4N5IdsNs3Ids9getSampleEiddRKNSt6vectorIdEEi) to the C++ API. It also fixes a bug in the identifiers library (affecting builds with Data Dictionary>=3.41.0) and the compatibility of example codes with DD4.

### AL-Python
_The AL-Python repository contains the Python API of the Access Layer. It depends on the Data Dictionary and requires Numpy._

Version 5.4 of [AL-Python](https://git.iter.org/projects/IMAS/repos/al-python/browse?at=refs%2Ftags%2F5.4.0) was released in December. It adds the function [``DBEntry.get_sample``](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/python/5.4/api_dbentry.html#imas.DBEntry.get_sample) to the Python API. It also fixes a bug in DBEntry closing and the compatibility of example codes with DD4.

> **End-of-life**: this is the finale feature release we foresee for AL-Python. We will stop developing this API further, as it has redundant functionalities and has a much harder to maintain code base compared to [IMAS-Python](https://github.com/iterorganization/IMAS-Python). Developers of applications that use this API are invited to migrate to IMAS-Python instead.

### AL-Matlab
_The AL-Matlab repository contains the Matlab API of the Access Layer. It depends on the Data Dictionary._

Version 5.4 of [AL-Matlab](https://git.iter.org/projects/IMAS/repos/al-matlab/browse?at=refs%2Ftags%2F5.4.0) was released in December. It adds the function [``ids_get_sample``](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/matlab/5.4/api_ids.html#ids_get_sample) to the Matlab API.

### AL-Java
_The AL-Java repository contains the Java API of the Access Layer. It depends on the Data Dictionary._

Version 5.4 of [AL-Java](https://git.iter.org/projects/IMAS/repos/al-java/browse?at=refs%2Ftags%2F5.4.0) was released in December. It adds the method [``getSample``](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/java/5.4/api_ids.html#ids_type.getSample(int,%20String,%20double,%20double,%20double[],%20int)) to the Java API and fixes the compatibility of example codes with DD4. 



## IDStools 
_IDStools is a heterogeneous collection of Python scripts, modules and functions contributed by the community. Some tools are generic (e.g. apply to any IDS like `idscp`, `idsdiff`), others are use-case specific (e.g. focusing on a specific IDS or group of IDSs like `plotequilibrium` or `plotmachinedescription`). They may help users to explore and manipulate IMAS databases, data-entries and IDSs._

Version 2.1 of [IDStools](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=refs%2Ftags%2F2.1.0) was released in December. It changes the data access API from the legacy AL-Python to now use IMASPy (or IMAS-Python with a small change of ``import``). This change of API is transparent for users (no changes in CLI), enables lazy data loading, simplifies the access to metadata (units, coordinates) and offers support for manipulating IDS in different Data Dictionary versions. Besides the internal changes, this version introduces the following improvements:

- removal of deprecated tools (``create_validation_schema, idschk, validate_db_entry`` are superseeded by [ids-validator](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IDS-Validator/index.html));
- a new [``plotequicomp``](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.1.0/plotequicomp.html) contributed by Lynton Appell;
- additional options for [``plotequilibrium``](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.1.0/plotequilibrium.html), [``plothcd``](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.1.0/plothcd.html), [``idsdiff``](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.1.0/idsdiff.html);
- various fixes and improvements for console output.

The API documentation and description of each command line tools can be found [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.1.0/index.html).



## GGD-VTK 
_GGD-VTK is a plugin that aims at importing and visualizing in Paraview any meshes and associated quantities stored in the Generalized Grid Description structures of the IDSs._

Version 1.0 of [GGD-VTK](https://git.iter.org/projects/IMEX/repos/ggd-vtk/browse?at=refs%2Ftags%2F1.0.0) was released in February. Its data access 
stack was redesigned to use IMASPy (or IMAS-Python with a change of ``import``) instead of the legacy AL-Python. This enables lazy loading of IDS data and a more convenient access to metadata, has a functioning progress bar and improves 
logging messages. Besides these internal improvements, it also introduces the following new features:

- a new command line tool `vtkggdtools` to convert GGD to VTK, see the [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/GGD-VTK/cli.html#convert-ggd-to-vtk-using-the-cli);
- GGD readers with support for the following IDSs: ``edge_profiles, edge_sources, edge_transport, mhd, radiation, runaway_electrons, wall, equilibrium, distribution_sources, distributions, tf, transport_solver_numerics, waves``;
- a JOREK GGD reader (right-most picture) for ``mhd, radiation, plasma_profiles`` IDS with [additional options](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/GGD-VTK/jorek_reader.html#tuning-the-bezier-parameters) to tune the Bézier parameters (a complete description of how JOREK stores its coeficients into the GGD structure is given in this [example](https://imas-data-dictionary.readthedocs.io/en/latest/ggd_guide/examples.html#mhd-example-combined-unstructured-and-fourier-space) of the IMAS-Data-Dictionary documentation);
- several non-GGD readers that can read and display other types of data from IDS (they can then be combined with GGD visualization in the Paraview pipeline):
    - [1D profiles](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/GGD-VTK/1d_profiles_reader.html)  reader for ``core_profiles`` and ``core_sources``;
	- [beam](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/GGD-VTK/beam_reader.html#) reader (left-most picture) for ``ec_launchers``;
	- [line of sight](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/GGD-VTK/los_reader.html) reader (middle-picture) for ``bolometer, bremsstrahlung_visible, ece, hard_x_rays, interferometer, mse, polarimeter, refractometer, soft_x_rays, spectrometer_uv/visible``
	- [position](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/GGD-VTK/position_reader.html#position-reader) reader for a few structures in ``barometry, langmuir_probes, magnetics``;
	- [wall limiter](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/GGD-VTK/wall_limiter_reader.html) reader.

![beam](ggd-vtk-beam-10m.png){height=205px} ![los](ggd-vtk-los.png){height=205px} ![jorek](ggd-vtk-jorek-iso.png){height=205px}

> **Event**: a training event for GGD-VTK will be organize at IO and online in June 17-18. During the two half-days will be presented all the latest features of the tool, with some hands-on for typical use-cases and the possibility to get some support from our experts. This training will be added shortly to the [event calendar](https://confluence.iter.org/display/IMP/calendars), together with the connection details.


# SDCC news (ITER's Scientific Data and Computing Center)

As the SDCC servers move physically to their final positioning and configuration, a few interruptions and partial downtimes are to be expected over the coming weeks up until mid-July (when the new system is expected to be fully ready). Note that partitions (which will be renamed in the process) will be moved at different times, so users should still be able to continue submitting jobs throughout the entire process. 

New disk quota will be introduced on the new filesystem (with a warning at 1TB and a hard limit at 5TB). Later (probably in Q3), 2-Factor Authentication will be required to access the SDCC from external networks (via NoMachine or ssh). More information will be sent by email ahead of each major step and any planned downtime.




# Events and opportunities

## Past events

In case you've missed them, here is a quick summary and some resources from past events.

### 1st Conference on Open Source Software for Fusion Energy (OSSFE)

IMAS Open Sourcing status and plans were presented on March 18 at the first conference on Open Source Software for Fusion Energy ([OSSFE](https://ossfe.github.io/OSSFE_2025/)). You can find the [slides openly accessible online](https://olivhoenen.github.io/OSSFE-2025/) for this talk. This first occurrence of the conference was held online and recorded more than 200 participants from all over the world, spanning universities, research laboratories and private companies (some [numbers here](https://ossfe.github.io/OSSFE_2025/plot)). It was an inspiring day packed with engaging talks, posters and some tutorials, on a wide range of open-source tools for fusion. Kudos to the organizers, we are looking forward to OSSFE turning into a regular event.

An award for the **best open-source project** went to **[TORAX](https://github.com/google-deepmind/torax)**, a differentiable tokamak core transport simulator developed in Python-JAX. Jonathan Citrin, one of the lead developers of TORAX, kindly nominated ``IMAS-Data-Dictionary`` and ``IMAS-Python`` as its favorite dependencies: _"A standardized data ontology and definitions, together with a performant Python library for data interface and analysis, is key for enabling large-scale validation and calibration of codes like TORAX against multi-machine data and multi-code outputs. I truly appreciate the efforts the ITER team has made to open source these important projects to the wider community. We have just started, with the key help of ITER and partners, in porting TORAX I/O to IMAS"_.




# Staying in touch

- Without an ITER account: You can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-1c25gg4d1-rpiKnfQjIVBTBrAn37x~yA)).
- With an [ITER account](https://www.iter.org/accountcreation): You can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server. (Subject to being covered by a suitable IMAS Collaboration Agreement or [IMAS Access Request](https://confluence.iter.org/display/IMP/IMAS+Access+Request).)
- Please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) if you want to share contributions to IMAS with the rest of the community (user stories, published results, news and milestones on ongoing developments) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to the targeted release branch when ready.

> **GitHub**: in addition the usual platforms above, you can now watch any of the repositories you are interested in within [https://github.com/iterorganization](https://github.com/iterorganization), and of course for each of them you are in control of the type of activity for which you would like to receive a notification. We will gradually put more content, pages with extra documentation as well as project plans.


