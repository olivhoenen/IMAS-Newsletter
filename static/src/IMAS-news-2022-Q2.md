---
title: |
  ![IMAS](./img/IMAS-logo.png){width=6cm}  
  Newsletter #2
date: August 2022
output:
  pdf_document:
    latex_engine: pdflatex
header-includes:
  - \usepackage{tcolorbox}
  - \newtcolorbox{myquote}{colback=lime!5!white, colframe=lime!75!black}
  - \renewenvironment{quote}{\begin{myquote}}{\end{myquote}}
  - \usepackage{hyperref}
  - \hypersetup{colorlinks=true, pdfborderstyle={/S/U/W 1} }
---

 

# Introductory note

Summer is here and some of you are on a well deserved vacation while others may use this time off from teaching duties to focus on research and coding. In all cases, we hope you will enjoy this second IMAS newsletter, which comes in complement to information available in the [Confluence pages](https://imas.iter.org) as well as announcements on the [imasusers' Slack](https://imasusers.slack.com).
With the delayed start of the IMAS Support Framework Contract (due to lengthy discussions on its general terms and conditions), it was particularly challenging to keep up with the self-imposed objective of a quarterly newsletter. We apologize for falling behind schedule and encourage you as IMAS users and developers to help by sending your contributions: user's stories, published results, news and milestones on ongoing developments in IMAS, etc... Contact us at [imas-support@iter.org](mailto:imas-support@iter.org) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to `develop` when ready.


# Latest IMAS software releases

## Data-Dictionary

Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table to obtain motivations and more information about these changes, with links to relevant JIRA trackers and Bitbucket pull requests.

> **Reminder**: The definition of physics constants was removed from the Data-Dictionary repository in tag [3.35.0](#DD3.35.0), consequently, starting from this 3.35.0 version the Data-Dictionary **requires** Access-Layer version to be [4.10.0](#AL4.10.0) or above.


### [3.37.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.37.0) {#DD3.37.0}

This version was released on 3 August 2022. It brings extensions to the following IDSs: [`spectrometer_visible`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/spectrometer_visible.html), [`pulse_schedule`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/pulse_schedule.html), [`pf_active`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/pf_active.html), [`mhd`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/mhd.html), [`equilibrium`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/equilibrium.html) and [`summary`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/summary.html).
It modifies the [`gyrokinetics`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/gyrokinetics.html), [`wall`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/wall.html) and [`ec_launchers`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/ec_launchers.html) IDSs. It adds a new geometry type (`thick line`) in [`pf_active`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/pf_active.html) and [`pf_passive`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/pf_passive.html). 
Finally, it clarifies the definitions of coil current and voltage for the [`coils_non_axisymmetric`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/coils_non_axisymmetric.html) IDS and adds `full_wall` as an allowable `ggd` grid subset.

A full description of all IDSs in this version can be found in the [html description](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/html_documentation.html) of the Data Dictionary.


### New review procedures

A new document describing the procedure to follow when reviewing modifications to the Data Dictionary is being prepared. This new procedure will ensure a better representation of experts within the ITER Members, as recommanded by IMEG, as well as help make the IMAS DD a data standard for the fusion community. This procedure [ITER_D_7TD5Z3](https://user.iter.org/default.aspx?uid=7TD5Z3) can be consulted in IDM next to other reference documents for the IMAS Data Model. 


## Access-Layer

An updated version of the Access-Layer User Guide [v1.9](https://user.iter.org/?uid=YSQENW&version=v1.9&action=get_document) is now available and covers updates up to 4.11.0. In addition, release notes with links to relevant JIRA trackers being addressed can be found [here](https://confluence.iter.org/display/IMP/Access+Layer).

### [4.11.0](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.0) {#AL4.11.0}

This version was released on 3 August 2022. It introduces a new set of functions (in Fortran, Python and C++) for serializing an IDS into a flat buffer and de-serializing the obtained buffer back into an IDS. Please refer to section 5.18 of the [User Guide](https://user.iter.org/?uid=YSQENW&version=v1.9&action=get_document) for the description of this serialization API. It also addresses the following issues:

- a bug and performance improvement in the ASCII backend;
- the behaviour of time slicing with linear interpolation and when quantities do not have a constant size (in MDSplus and HDF5 backends);
- implements the missing linear interpolation of arrays of structure slicing in the memory backend;
- corrects the value of `EMPTY_INT`, memory leaks when reading IDS data, a bug in tensorization of edge grids and the behavior of previous sample slicing in the HDF5 backend.

Finally, it adds new environment variables to control the read and write cache sizes to allow further performance tweaking when using the HDF5 backend. Details on these variables can be found in section 5.17 of the [User Guide](https://user.iter.org/?uid=YSQENW&version=v1.9&action=get_document).

> **Note**: `4.11.x` is expected to be the last version 4 feature release, with only small bug fixes subsequently published, so we can focus on releasing version 5 (more information on AL5 [here](#AL5)). 


### [4.10.2](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.10.2) {#AL4.10.2}

This version was released on 24 May 2022. It fixes a bug in the C++ interface when using the ASCII backend and corrects a potential regression introduced with 4.10.0. It enables the HDF5 backend to write multiple slices at once and fixes a bug in the holding paths map. It extands the examples to test HDF5 in addition to MDSplus. It fixes a bug inthe linear interpolation mode was fixed in the memory backend (although linear interpolation is not yet implemented for dynamic arrays of structures).
Finally, support in all languages' interfaces was added for the following environment variables that control behaviour:

- `IMAS_AL_DISABLE_OBSOLESCENT_WARNING=1` to avoid printing warnings when writing data in a field marked as obsolescent (feature introduced in 4.10.0);
- `IMAS_AL_DEFAULT_BACKEND` to specify the backend to use when not explicitly given in the API;
- `IMAS_AL_FALLBACK_BACKEND` to specify a secondary backend to try reading from when the specified or default backend fails to open a data-entry.

More information can be found in section 5.17 of the [User Guide](https://user.iter.org/default.aspx?uid=YSQENW&version=v1.9).



## IDStools

As this Python toolbox contains free contributions of many developers from the community and tries to tackle a wide variety of needs, it historically lacks uniform command-line interfaces (CLI) and documentation. We plan a version `2.0` with updated and standardized CLI, a contribution guideline and a documentation page for listing and describing all available tools and commands.


### [1.13.0](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=refs%2Ftags%2F1.13.0) {#IDSTOOLS1.13.0}

This version was released on August 5 2022. It contains minor fixes and improvements to `scenario_summary` (including the capability to list the date associated with the last data-entry change) and to various plotting scripts such as `ecray`, `hcd_waves_plot.py`, `hcd_distributions_plot.py`, `ec_plot.py`, `nb_plot.py` and `kinplot`.
It introduces a few new modules to facilitate the re-use of functionalities from existing command-line tools in various other contexts:

- `idsdiff` (`from idstools import idsdiff`) allows comparing two IDSs (including when NaNs are present);
- `idschck` (`from database_tools import idschk`) allows validating IDS data, given a validation schema in Yaml format and checking for array's coordinates consistency;
- `idslist` (`from idstools import idslist`) provides functions to list all IDS types and all IDSs with data in a given data-entry;
- `idsperf` (as a command-line tool and module `from idstools import idsperf`) provides functions to measure the performance of various access patterns for the given IDS data.

Using some of these new tools and functionalities, Marc Vidal developed various tools to work across all data entries of a given database during his 1-month internship at ITER:

- the `db_helpers` module (`from database_tools import db_helpers`) provides functions to list all data entries in a given database in MDSplus and HDF5 (as a list of pairs `(shot,run)`);
- the `db_converter.py` script can convert entire databases to a different format (e.g. to convert MDSplus databases into HDF5) and optionally apply validation checks in the process (still experimental);
- the `db_backend_benchmark.py` script compares the performance of reading IDSs with MDSplus and HDF5 backends;
- the `db_extractor.py` allows reading a specific IDS value in all data entries in which it is present.

More information on these tools and early backend comparison results can be found in this internship [report](https://user.iter.org/?uid=7TD988).


# Ongoing developments

## Persistent Actor Framework 

A European consortium led by DIFFER is working with IO to deliver a new framework to support the execution of IMAS actors that are running independently of each other during the entire coupled simulation. Compared to current IMAS workflows, these actors will retain their internal state, perform checkpoint/restart in a coherent state and exchange IDS data with their peers through direct network communications. This framework, based on [MUSCLE3](https://github.com/multiscale/muscle3), has a flexible API (available in Python, C++ and Fortran) that allows for more complex constructs than the traditional `receive observation - compute step - send observation` execution loop. The first release for testing is expected in Q4 2022. In 2023, two representative applications will be demonstrated: co-simulation between the Plasma Control System Simulation Platform (PCSSP) Simulink models and IMAS Python actors, and the separation of an MPI actor from existing Python workflow to avoid restarts at each iteration.


## Access-Layer version 5 {#AL5}

Now that we have [announced](#AL4.11.0) a feature freeze for Access-Layer 4, we will focus on completing the development and preparing the documentation for the first release of Access-Layer 5 (see [develop5](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Fheads%2Fdevelop5) branch and related pull-requests).
The following changes will be part of the future `5.0.0` targeted by the end of the year:

- a simple and more flexible API to open data sources through a URI (the legacy API with `shot/run` and `user/database/version` is kept for backward compatibility);
- a renaming of library and pkg-config files to streamline the makefiles, especially in Fortran (no vendor-specific names but a single `al-fortran`, this will require minor adaptation of code's makefile);
- a new layout to store MDSplus files with a single data entry per folder (as for HDF5) to remove historical limitations in the shot and run numbers (with a tool to adapt existing databases to the new layout).



# SDCC news (ITER's Scientific Data and Computing Center)

## Compilation speed with GPFS (e.g. for Continuous Integration)

Code developers from various groups have raised slow compilation times on SDCC since migrating from CentOS7 to CentOS8. After several months of investigation, thanks to the SDCC team's effort and relentless reporting and testing from the community's developers, the installation of Spectrum Scale client version 5.1.3.1 (done on 20 July 2022) now allows compilation jobs on Bamboo CI servers to finish between 1.5 and 3 times faster. 

> **Note**: this upgrade is not yet available on the login nodes and is planned to be installed at the end of August during network maintenance.


## New procedure to access software repositories

IT implemented a new procedure to streamline requests for access to IMAS software repositories (available since 2 August 2022). All users shall now make their motivated requests through IT's [Service Desk](https://jira.iter.org/servicedesk/customer/portal/1) portal. There you will find under the [User Accounts](https://jira.iter.org/servicedesk/customer/portal/1/group/3) group a dedicated [Request page](https://jira.iter.org/servicedesk/customer/portal/1/create/257) with a standardized request form. In this form, you can select specific IMAS software repositories, the type of access requested (read-only or read/write) and provide a brief explanation justifying the request. 



# Events and opportunities

## HDF5 European User Group meeting

Co-hosted by ITER's Control Division and the HDFgroup, HDF5 European users and developers have gathered at the IO HQ from 31 May to 2 June 2022.  As HDF5 is one of the available storage backends in IMAS and the primary data storage solution for CODAC, we were particularly interested in learning about advanced features, new tools, and feedback from other communities using the library to store their data. Information and talks are available at [www.hdfgroup.org/hug/europeanhug22/](https://www.hdfgroup.org/hug/europeanhug22/).

Of particular interest was [H5web](https://h5web.panosc.eu/), a slick solution to browse and plot HDF5 data. Early tests with IDS data show that while it currently lacks the understanding of the Data-Dictionary metadata, the h5web Jupyter-Lab extension already allows for quick browsing and visualizing (plots in 1D and 2D, including slicing for data in dimensions greater than 2) of IMAS datasets stored in HDF5, as shown in the picture below.

![2D equilibrium plot with h5web extension within Jupyter-lab\label{h5web}](./img/jupyterlab_h5web_equil.png){width=100%}


## Opportunities to work at the ITER Organization on IMAS

Within the [new ITER postdoctoral program](https://www.iter.org/education/international/otherpostdoctoral), two projects are currently open for applicants until 31 August 2022: one on plasma boundary modelling and the other on equilibrium reconstructions. Please refer to [iter.org/jobs](https://www.iter.org/jobs) for more information and other opportunities, and please pass on these details to anyone you think may be interested.




# Staying in touch

- Without an ITER account: you can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-oqqbwz9v-R6vthSQuZFld75fwF45BCg))
- With an [ITER account](https://www.iter.org/accountcreation): you can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server.
- Participating in the newsletters: if you want to share with the community work and results you have been working on in IMAS, or if you have general comments on this newsletter content and format, do not hesitate to contact us at [imas-support@iter.org](mailto:imas-support@iter.org). 

The next newsletter will come out in autumn.
