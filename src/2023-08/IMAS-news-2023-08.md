---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #5
date: August 2023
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

This fifth IMAS newsletter comes in addition to information available in the [Confluence pages](https://imas.iter.org) as well as announcements on the [imasusers' Slack](https://imasusers.slack.com). You can find all previous newsletters [here](https://confluence.iter.org/display/IMP/IMAS+Newsletter). 

With this newsletter, we are happy to launch the first release of Access-Layer version 5 (AL5), almost two and a half years after the first commits on this development were made. While the basic API does not change much or at all, which allows maintaining backward compatibility with applications developed for AL4, it brings long-awaited features such as URIs, a fully functional UDA backend for authenticated remote access to IDS data, and modern documentation for all supported languages. Since this is a first release, not every aspect will be perfect yet, but we hope the new functionalities will bring advantages and that the transition from using AL4 will be straightforward in most cases. For the time being, we will continue to maintain AL4 and release bug fixes regularly.

Also worth mentioning in this preamble is the survey we have launched on IDS mapping at the various experiments within the ITER Members. With this knowledge, better mapping tools, documentation and training (see the event section of this newsletter), we hope that more experimental data will be translated to the IMAS data-model representation. 





# Latest IMAS software releases


## Data-Dictionary
_The Data-Dictionary is the representation in XML (+ a small Python module) of all Interface Data Structure (IDS) that compose the IMAS data model. It is the most important and least optional part of the IMAS infrastructure.
Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table for more information about these changes and links to the relevant JIRA trackers and Bitbucket Pull Requests._

### New documentation search tool

A new search tool dedicated to the Data Dictionary documentation is being developed and is available for testing [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/search_tool/index.html). The basic search capability allows finding IDS fields through their name or description and the advanced search (available after clicking on the black triangle) allows searching for a specific data type or data with a given coordinate. 
While this tool is still under development, please do not hesitate to record any issues you may find in [JIRA](https://jira.iter.org/secure/CreateIssue!default.jspa), or to submit other feedback or feature requests.


### [3.39.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.39.0)

This version, released on 30 June 2023, introduces four new IDSs: [`b_field_non_axisymmetric`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/b_field_non_axisymmetric.html), [`focs`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/focs.html), [`reflectometer_fluctuation`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/reflectometer_fluctuation.html) and [`runaway_electrons`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/runaway_electrons.html). 

It extends the following IDSs: [`core_profiles`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/core_profiles.html), [`edge_profiles`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/edge_profiles.html), [`edge_transport`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/edge_transport.html), [`equilibrium`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/equilibrium.html), [`langmuir_probes`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/langmuir_probes.html), [`pulse_schedule`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/pulse_schedule.html), [`reflectometer_profile`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/reflectometer_profile.html), [`spectrometer_x_ray_crystal`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/spectrometer_x_ray_crystal.html) and [`waves`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/waves.html). It also extends the [`coordinate_identifier`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/utilities/coordinate_identifier.xml) list and clarifies its definition.

> **Compatibility warning**: while the addition of the `profiles_2d` structure in the `core_profiles` IDS is, in principle, backward compatible, a bug in the MDSplus backend implementation of the Access-Layer will not allow reading data stored for `DD <= 3.38.1` if you are using a `3.39.0`-based Access-Layer, unless you built it with `AL >= 4.11.5`. Other backends are not affected.

It adds a fibre bundle description in the [`camera_ir`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/camera_ir.html), [`camera_visible`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/camera_visible.html) and [`spectrometer_visible`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/spectrometer_visible.html) IDSs.

It modifies the [`plasma_initiation`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/plasma_initiation.html) IDS, 
revises the `filter_spectrometer` structure of the [`spectrometer_visible`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/spectrometer_visible.html) IDS, changes the node types to complex numbers for the `e_field` and `b_field` components of the `full_wave` structure in [`waves`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/waves.html) IDS, implements a full redesign of the [`spectrometer_mass`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/spectrometer_mass.html) IDS and fixes a wrong definition of the [`average triangularity`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.39.0/equilibrium/DefinitionEqBoundary.svg) in `equilibrium` IDS.

To prepare their future removal from Data-Dictionary version 4, all `*_error_index` fields have been marked _obsolescent_. To improve the recording of provenance, a new description node has been added to the `code` structure, and a new `plugins` structure has been added to `ids_properties` (to prepare for new features in Access-Layer 5). 

Finally, it adds in the Python `data_dictionay.idsdef` module a new function `list_ids_fields` that lists all fields of an IDS tree and introduces a new XSL template `coordinate_validation` to better verify the consistency of changes applied to the IDS definitions as part of the CI pipeline of the Data-Dictionary.



## Access-Layer
_The Access-Layer library offers a multi-language API to read, write and manipulate data corresponding to IDSs of the Data-Dictionary. While there are other tools and libraries to manipulate IDSs (e.g. IMASPy and OMAS, both for Python), the Access-Layer is, as far as we know, the only solution that covers Fortran, C++, Python, Matlab and Java programming languages.
Release notes for the Access-Layer, including links to relevant JIRA trackers, can be found [here](https://confluence.iter.org/display/IMP/Access+Layer)._


### [5.0.0](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F5.0.0)

The new major version of the Access-Layer was released on 4 August 2023. At a glance, it implements the following functionalities and changes: 

- A new URI API to identify a data-entry (replacing the legacy `user,database,version,shot,run,backend`);
- Change of MDSplus file layout to remove historical shot,run numbers limitations and to better isolate each data-entry;
- A complete redesign of the UDA backend to allow reading IDS from a remote UDA server;
- Removal of deprecated API (e.g. `imas.ids` in Python) and renamings for libraries and pkg-config files (C++ and Fortran);
- Addition of a new `validate` function (currently only available in Python but other languages will follow in the next release);
- Addition of an experimental `plugins` middleware infrastructure (not used at the moment unless plugins are installed and the environment variable `IMAS_AL_ENABLE_PLUGINS=TRUE` is set);
- New Sphinx-based user and API documentation for all languages: [C++](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/cpp/5.0/index.html), [Fortran](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/5.0/index.html), [Java](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/java/5.0/index.html), [Matlab](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/matlab/5.0/index.html) and [Python](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/python/5.0/index.html).

While we have tried to make this release as compatible as possible with current applications developed with AL4, there are a few aspects that require 
your attention (e.g. updating Makefiles and recompiling, adapting the layout for existing MDSplus databases, ...): hints and guidelines 
are summarized in a [cheat sheet](https://confluence.iter.org/display/IMP/AL5+cheat+sheet) (also attached to this newsletter for your convenience).

> **Install note:** We strongly advise you to use the latest `develop` branch of the [`installer`](https://git.iter.org/projects/IMAS/repos/installer/browse?at=refs%2Fheads%2Fdevelop), or the version `1.10.0` when available (currently under pull-request). Building with the UDA backend requires `UDA >= 2.7.1` installed with Cap'n'Proto support. 


### [4.11.7](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.7)

This patch version was released on 28 August 2023. It fixes a memory leak in the MDSplus backend, ensures that the Python interface is compatible with `Cython >= 3.0` and corrects the protocol's recording in the serialization API of the MATLAB interface.

### [4.11.6](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.6) 

This patch version, released on 1 August 2023, fixes a bug in the Memory backend when a single field of an IDS exceeds 2GB.

### [4.11.5](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.5) 

This patch version was released on 7 July 2023. It fixes an important backward compatibility issue in the MDSplus backend (in the case of new dynamic arrays of structure being added to an IDS, as highlighted in the description of the `3.39.0` Data-Dictionary release), the HDF5 backend for a bug related to the handling of timebases in specific cases (note that such a case is not present in the `3.39.0` DD release), and the handling in the Python and MATLAB APIs of the `type_change` type of NBC tag. It also improves verbosity control by adding the `dump` function in Python HLI (allowing printing only fields of an IDS if they contain data) and by introducing the `IMAS_AL_DISABLE_INTERPOLATION_WARNING` environment variable to remove warning messages when linear interpolation is requested but is not possible. For more information, please refer to the Access-Layer [User Guide v1.11](https://user.iter.org/default.aspx?uid=YSQENW&version=v1.11).

> **Note:** After the release of version v1.11 of the [User Guide](https://user.iter.org/default.aspx?uid=YSQENW&version=v1.11), the documentation of the Access-Layer will no longer be maintained as a Word document in IDM. 
> Please refer to AL5 release notes for more information on the new documentation system.


### [4.11.4](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.4) 

This patch version, released on 10 May 2023, fixes a bug in HDF5 and ASCII backends when reading allocated arrays with empty strings. It also addresses a memory leak in the `close` method of the old `imas.ids` Python API (used in FC2K). 



## IDStools [1.14.1](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=refs%2Ftags%2F1.14.1)
_IDStools is a heterogeneous collection of Python scripts, modules and functions contributed by the community. Some tools are generic (e.g. `idscp`, `idsdiff`), others are use-case specific (e.g. `equiplot`, `kinplot`). They may help users to explore and manipulate IMAS databases, data-entries and IDSs._

This version was released on 22 June 2023 and brings the following changes:

- marking a few redundant scripts as deprecated (to prepare for their removal in upcoming version 2);
- updating the source code for some scripts to replace usage of the old `imas.ids` Python API for `imas.DBEntry`, such as these will work with both AL4 and AL5; 
- updating [`idstools.db_tools`](https://git.iter.org/projects/IMAS/repos/idstools/browse/idstools/db_tools.py?at=refs%2Ftags%2F1.14.1) used by [`imasdbs`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/imasdbs?at=refs%2Ftags%2F1.14.1) to cope with the new MDSplus DB layout introduced in AL5;
- implementing some improvements in [`idschk`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/idschk?at=refs%2Ftags%2F1.14.1) and related [`validation schemas`](https://git.iter.org/projects/IMAS/repos/idstools/browse/database_tools/validation_schemas?at=refs%2Ftags%2F1.14.1);
- adding new options to [`idsdump`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/idsdump?at=refs%2Ftags%2F1.14.1) to control verbosity (only available if using `AL >= 4.11.5`);
- adding a new `--interactive` option to [`idscp`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/idscp?at=1.14.1) to cover missing feature from `imasmerge_entries`.


## IMASPy [0.7.1](https://git.iter.org/projects/IMAS/repos/imaspy/browse?at=refs%2Ftags%2F0.7.1)
_IMASPy is a pure-python library to handle arbitrarily nested data structures. IMASPy is designed for, but not necessarily bound to, interacting with Interface Data Structures (IDSs) as defined by the Integrated Modelling & Analysis Suite (IMAS) Data Model._

This version was released on 17 July 2023. It brings an overhaul of the IMASPy API: following the Access Layer Python
HLI, there is a new `imaspy.DBEntry` class (with the same API as the Python HLI). This
class is used for opening/creating data entries and putting/getting IDSs. The old
`imaspy.ids_root.IDSRoot` is no longer available. Creating empty IDSs can be done with
the new `imaspy.IDSFactory` class. See the [IMASPy 5-minute introduction](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/intro.html)
for further details and examples.

Other noteworthy features in this release:

- Convert an IDS between different versions of the Data Dictionary in memory, taking
  *non-backwards-compatible* (NBC) changes into account. See [Conversion of IDSs between
  DD
  versions](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/api_overview.html#conversion-of-idss-between-dd-versions)
  for more details.
- IMASPy now tracks coordinates belonging to your data and allows easy access to them.
  See [Using coordinates of
  quantities](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/metadata.html#using-coordinates-of-quantities)
  for some examples.
- [Validate the consistency of your IDSs with
  IMASPy.](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/api_overview.html#ids-validation)
  A new feature has been added to check the compatibility between data and corresponding coordinates.

For any questions, comments or feedback you may have, you can contact the IMASPy team on the IMAS slack in #imaspy, 
or via IMAS JIRA tickets with *Component/s = IMASPy*.


## PyAL [1.4.3](https://git.iter.org/projects/IMAS/repos/pyal/browse?at=refs%2Ftags%2F1.4.3)
_PyAL is a legacy light wrapper around the Python interface of the Access-Layer. It is only used by FC2K when generating Python actors._

This version was released on 10 July 2023. It brings the following patches and features to FC2K-generated actors:

- Add optional kwarg `mpi_nranks` to allow the number of MPI ranks to be passed directly to `mpi_actors.mpi_run_actor`
- Avoid simulation failure with `os.makedirs` for existing tmpdbhost directory
- Fix a memory leak at the close of the environment (with `AL >= 4.11.4`, this shall address most leaks in FC2K Python actors)


## UDA [2.7.1](https://github.com/ukaea/UDA/releases/tag/2.7.1)
_UDA (Universal Data Access) is a library to provide data over the network in a unified data object._

This version, released on 29 June 2023, fixes all issues discovered when testing the UDA backend of AL5. 
Please use this version if you want to build AL5 with UDA support. 
See [release notes](https://github.com/ukaea/UDA/releases/tag/2.7.1) for more information.

> **Install note**: Setting up a UDA 2.7 server for remote access of IDS data requires the addition of the new [`imas_plugin`](https://git.iter.org/projects/IMAS/repos/uda-plugins/browse/source/imas/help.md?at=refs%2Fheads%2Fdevelop).


## Viz [2.7.2](https://git.iter.org/projects/VIS/repos/viz/browse?at=refs%2Ftags%2F2.7.2)
_Viz is a general-purpose visualization tool with a GUI that allows browsing and plotting IDS quantities._

This version was released on 31 August 2023. It is now based on the GUI toolkit `PySide6` rather than `PyQt5`, fixes issues in highlighting fields with available data, fixes issues when reading two occurrences of the same IDS and corrects maximum occurrence discovery. 

> **Note**: Version 2.7 refactored Viz internals to replace `PyQt5` with `PySide6`. This change is motivated by the need for a more recent version 6 and the more permissive licence of `PySide` compared to `PyQt`. You may need to remove `.imasviz/VizGeneratedCode` if you previously used `Viz < 2.7`.



# Ongoing developments

## SimDB services and policies

Now that Access-Layer 5 has been released and the UDA server installed at ITER is fully functional, the SimDB services to manage IMAS simulations (both locally and site-wide) are close to being put into production at ITER. The `Dashboard` ([https://simdb.iter.org/dashboard/](https://simdb.iter.org/dashboard/)) is now configured for single authenticated access at the firewall level and can be tested already (even if the served scenario database is not yet the final one). The current focus is on finalizing the policies for ingestion, aliasing, validation (and associated rules), and approval of new simulations in the ITER scenarios database. 

## IDStools v2 

The restructuring of IDStools continues in the [develop2](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=develop2) branch. A CI plan was added to check the build, test coverage and generate the documentation, which is now available [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/devdocs/index.html). The next steps before a first release of this v2 concern the addition of contribution guidelines, improved tests coverage and the adaptation of missing functionalities from IDStools v1. 



# SDCC news (ITER's Scientific Data and Computing Center)

## Automatic deployment of develop-based version of core tools

To allow tests and usage of the latest features and fixes without waiting for the next official release, we now deploy on SDCC several tools based on their latest development branch version. At the moment, it concerns only three software listed in the table below:

| Module | Description | 
| ------ | ----------- |
| `IMAS/dev3-2020b` | This brings the latest [`develop/3`](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Fheads%2Fdevelop%2F3) version for the Data-Dictionary (DD3) together with latest [`develop`](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Fheads%2Fdevelop) version of the Access-Layer (AL5) |
| `IMAS/dev4-2020b` | This brings the latest [`develop/4`](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Fheads%2Fdevelop%2F4) version for the Data-Dictionary (DD4) together with latest [`develop`](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Fheads%2Fdevelop) version of the Access-Layer (AL5) |
| `IDStools/dev-intel-2020b` | This brings the latest [`develop2`](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=refs%2Fheads%2Fdevelop2) version of IDStools |


## Availability of databases in AL5 layout (MDSplus)

Most public databases produced with AL4's MDSplus backend are now also available for AL5. If you notice that a data-entry or a database is not yet mapped to the new AL5 layout (for MDSplus), please submit a tracker on [JIRA](https://jira.iter.org/projects/IMAS) or drop a message on [Slack](https://imasusers.slack.com).

## SLURM quota towards fair share

Since 19 June, a single user will have a concurrent limit of 56 compute nodes (approximately 20% of current total resources). This can be changed, and special reservations can be granted at any time but it requires a written justification endorsed by IO line management (Section Leader/Division Head).


# Events and opportunities

## MUSCLE3 webinar

While the project on the Persistent Actor Framework comes to an end, we are going to organize an online seminar that will cover:

- the developments made in MUSCLE3 and Access-Layer as required for applying this to IMAS, 
- an overview of a few demonstrator applications being developed and what MUSCLE3 brings for these use cases,
- a summary of lessons learned, considerations on multiscale coupling schemes and perspectives.

> This 1-hour webinar will be held on **20 September 2023 at 14:30 CEST**. Connection details: Microsoft Teams meeting, [click here to join the meeting](https://teams.microsoft.com/l/meetup-join/19%3ameeting_NjI0NmNhNjctNjU4OC00MjY2LTk2ZWQtOWJkMWUyMzVjYmY4%40thread.v2/0?context=%7b%22Tid%22%3a%2209e89d02-ee53-4258-b2ed-0590d72a6f21%22%2c%22Oid%22%3a%2275e42c8f-3a75-4e3d-890e-990082762a57%22%7d) or [join on the web](https://www.microsoft.com/microsoft-teams/join-a-meeting) with meeting ID: `380 314 937 283` and passcode: `srLx9o`. Calendar invite is available at [imas.iter.org](https://confluence.iter.org/download/attachments/59869048/IMAS%20webinar%20%20the%20MUSCLE3%20Persistent%20Actor%20Framework.ics?version=1&modificationDate=1693408546883&api=v2).

## IMASPy webinar: beginners training

IMASPy has received dedicated attention since the beginning of the year and is now getting closer to a first stable release (v1.0).
Thus it is a good time to hold a webinar based on the basic training material being prepared for this library. The content of this 
2h webinar/training will be the following:

- overview of the IMASPy's concept and code structure,
- installation of the library,
- from Access-Layer Python interface into IMASPy API, including hands-on,
- getting further (switching and mapping data between versions of the Data-Dictionary, etc...).

> This 2-hour training will be held on **20 October 2023 at 14:00 CEST**. Connection details: Microsoft Teams meeting, [click here to join the meeting](https://teams.microsoft.com/l/meetup-join/19%3ameeting_Njg0Y2UxN2MtZTY1Ny00N2ZlLTk2NmYtMDE2N2E3ZDY0M2Ri%40thread.v2/0?context=%7b%22Tid%22%3a%2209e89d02-ee53-4258-b2ed-0590d72a6f21%22%2c%22Oid%22%3a%2275e42c8f-3a75-4e3d-890e-990082762a57%22%7d) or [join on the web](https://www.microsoft.com/microsoft-teams/join-a-meeting) with meeting ID: `361 673 585 72` and passcode: `6ZBLBy`. Calendar invite is available at [imas.iter.org](https://confluence.iter.org/download/attachments/59869048/IMAS%20webinar%20%20IMASPy%20overview%20and%20basic%20training.ics?version=1&modificationDate=1693408856413&api=v2).

## First hybrid workshop on experimental data mapping (with UDA mapping training)

We are organizing a new workshop focused on experimental data mapping in IMAS. This event will focus on UDA-related technologies: from installation, setup and usage of a UDA server, to the development of a data-access plugin and the definition of a mapping file. If it gathers enough interest in the community, it could become a recurrent forum where various experts from experimental devices within the ITER Members can discuss progress, issues, solutions and policies of experimental data mapping into IDSs.

> This first event will be held from **20 to 22 November 2023** (2.5 days) and will be hybrid: it will be hosted at ITER headquarters but remote connection will be available throughout the meeting. If you are interested in joining, please register directly on the event's page on Indico: [https://indico.iter.org/e/udamappings2023](https://indico.iter.org/e/udamappings2023). Registration will be open from 1 September to 6 October. 




# Staying in touch

- Without an ITER account: you can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-oqqbwz9v-R6vthSQuZFld75fwF45BCg))
- With an [ITER account](https://www.iter.org/accountcreation): you can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server. (Subject to being covered by a suitable IMAS Collaboration Agreement.)
- Please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) if you want to share your contributions in IMAS with the rest of the community (user's stories, published results, news and milestones on ongoing developments) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to `develop` when ready.

The next newsletter is scheduled before the end of the year.
