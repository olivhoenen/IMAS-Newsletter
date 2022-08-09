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

Summer is there and some are on a well deserved vacation while others may use this time off teaching duties to focus on research and code. In all cases we hope you will enjoy this second IMAS newsletter, which comes in complement to information available in the [Confluence pages](https://imas.iter.org) as well as announcements on the [imasusers' Slack](https://imasusers.slack.com).
As the start of the IMAS Support Framework Contract was delayed due to lengthy discussions on its terms and conditions, it has been particularly challenging to keep up with the self-imposed objective of a quaterly newsletter. We apologize for falling behind schedule and encourage you as IMAS users and developers to help by sending your contributions: user's stories, published results, news and milestones on ongoing developments in IMAS, etc... Contact us at [imas-support@iter.org](mailto:imas-support@iter.org) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to `develop` when ready.


# Latest IMAS software releases

## Data-Dictionary

Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table to obtain motivations and more information about these changes, with links to relevant JIRA trackers and Bitbucket pull requests.

> **Reminder**: The definition of physics constants was removed from the Data-Dictionary repository in tag [3.35.0](#DD3.35.0), consequently, starting from this 3.35.0 version the Data-Dictionary **requires** Access-Layer version to be [4.10.0](#AL4.10.0) or above.


### [3.37.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.37.0) {#DD3.37.0}

This version was released on August 3 2022. It brings extensions to the following IDSs: [`spectrometer_visible`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/spectrometer_visible.html), [`pulse_schedule`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/pulse_schedule.html), [`pf_active`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/pf_active.html), [`mhd`]((https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/mhd.html), [`equilibrium`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/equilibrium.html) and [`summary`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/summary.html).
It modifies the [`gyrokinetics`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/gyrokinetics.html), [`wall`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/wall.html) and [`ec_launchers`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/ec_launchers.html) IDSs. It adds a new geometry type (`thick line`) in [`pf_active`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/pf_active.html) and [`pf_passive`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/pf_passive.html). 
Finally it disambiguates the description of coil current and voltage for the [`coils_non_axisymmetric`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/coils_non_axisymmetric.html) IDS and adds `full_wall` as a possible `ggd` grid subset.

A full description of all IDSs in this version can be found in the [html description](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.0/html_documentation.html) of the Data Dictionary.


### New review procedures

A new document describing the procedure to follow when reviewing modifications to the Data Dictionary is being prepared. These new procedure will ensure a better representation of experts within the ITER Members, as generally commanded by IMEG and towards making the IMAS DD a data standard in the fusion community. This procedure [ITER_D_7TD5Z3](https://user.iter.org/default.aspx?uid=7TD5Z3) can be consulted in IDM next to other reference documents for the IMAS Data Model. 


## Access-Layer

An updated version of the Access-Layer User Guide [v1.9](https://user.iter.org/?uid=YSQENW&version=v1.9&action=get_document) is now available and covers updates up to 4.11.0. In addition, release notes with links to relevant JIRA trackers being addressed can be found [here](https://confluence.iter.org/display/IMP/Access+Layer).

### [4.11.0](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.0) {#AL4.11.0}

This version was released on August 3 2022. It introduces a new set of functions (in Fortran, Python and C++) for serializing an IDS into a flat buffer and de-serializing the obtained buffer back into an IDS. Please refer to the section 5.18 of the [User Guide](https://user.iter.org/?uid=YSQENW&version=v1.9&action=get_document) for the description of this serialization API. It also addresses the following issues:

- a bug and performance improvement in the ASCII backend,
- the behavior of time slicing with linear interpolation and when quantities do not have a constant size (in MDSplus and HDF5 backends),
- implements the missing linear interpolation of arrays of structure slicing in the memory backend,
- corrects the value of `EMPTY_INT`, memory leaks in read operations, a bug in tensorization of edge grids and the behavior of previous sample slicing in the HDF5 backend.

Finally it adds new environment variables to control the read and write cache sizes to allow further performance tweaking when using the HDF5 backend. Details on these variables can be found in section 5.17 of the [User Guide](https://user.iter.org/?uid=YSQENW&version=v1.9&action=get_document).

> **Note**: `4.11.x` is expected to be the last version 4 feature release, only small bug fixes will be published then, so we can make a push for releasing version 5 (more information on AL5 [here](#AL5)). 


### [4.10.2](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.10.2) {#AL4.10.2}

This version was released on May 24 2022. It fixes a bug in the C++ interface when using the ASCII backend and correct a potential regression introduced with 4.10.0. The HDF5 backend can now write multiple slices at once, a bug was fixed in the holding paths map and existing example have been extended to test HDF5 in addition to MDSplus. A bug in linear interpolation mode was fixed in the memory backend (but linear interpolation is not yet implemented for dynamic arrays of structures).
Finally support in all languages' interface was added for the following environment variable controlled behavior:

- `IMAS_AL_DISABLE_OBSOLESCENT_WARNING=1` to avoid printing warnings when writting data in a field marked as obsolescent (feature introduced in 4.10.0)
- `IMAS_AL_DEFAULT_BACKEND` to specify the backend to use when not explicitly given in the API
- `IMAS_AL_FALLBACK_BACKEND` to specify a secondary backend to try reading from when the specified or default backend failed to open a data-entry

More information can be found in section 5.17 of the [User Guide](https://user.iter.org/default.aspx?uid=YSQENW&version=v1.9).



## IDStools

As this Python toolbox contains free contributions of many developers from the community and tries to tackle a wide variety of needs, it historically lacks uniform command-line interfaces (CLI) and documentation. We plan this year to go towards a version `2.0` in which we will propose a contribution guidelines, rules for CLIs and a central page for listing and briefly describing all available tools and commands.

### [1.13.0](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=refs%2Ftags%2F1.13.0) {#IDSTOOLS1.13.0}

This version was released on August 5 2022. It contains minor fixes and improvements to `scenario_summary` (including the capability to list date associated with last data-entry change) and to various plotting scripts such as `ecray`, `hcd_waves_plot.py`, `hcd_distributions_plot.py`, `ec_plot.py`, `nb_plot.py` and `kinplot`.
It introduces a few new modules to facilitate the re-use of functionalities from existing command-line tools in various other contexts:

- `idsdiff` (`from idstools import idsdiff`) allows to compare equality of two IDSs (with a when NaNs are present)
- `idschck` (`from database_tools import idschk`) allows to validate IDS data, given a validation schemas (in Yaml) and now also with respect to array's coordinates consistency
- `idslist` (`from idstools import idslist`) provides functions to list all IDS types and all IDSs with data in a given data-entry
- `idsperf` (as a command-line tool and module `from idstools import idsperf`) provides functions to measure the performance of various access patterns for the given IDS data

Using some of these new tools and functionalities, a young intern, Marc Vidal, spent 1 month at ITER developing various tools to work accross all data-entries of a given database:

- the `db_helpers` module (`from database_tools import db_helpers`) provides functions to list all data-entries (as list of pairs `(shot,run)` in a given database in MDSplus and in HDF5)
- the `db_converter.py` script can convert entire databases to a different format (e.g. to convert MDSplus databases into HDF5) and optionally apply validation checks in the process (still experimental)
- the `db_backend_benchmark.py` script is comparing performance of MDSplus and HDF5 backends for reading IDSs present in both formats
- the `db_extractor.py` allows to read a specific IDS value in all data-entries in which this IDS is allocated

More information on these tools and early backend comparison results can be found in this internship [report](...).


# Ongoing developments

## Persistent Actor Framework 

A European consortium led by DIFFER is working with IO to deliver a new framework to support the execution of IMAS actors that are running independently of each others during the entire coupled simulation. Compared to current IMAS workflows, these actors will be able to retain their internal state, to checkpoint/restart in a coherent state and will exchange IDS data with the peers they are coupled with directly via network communications. This framework is based on [MUSCLE3](https://github.com/multiscale/muscle3), which has a flexible API (available in Python, C++ and Fortran) that allows for more complex constructs than the traditional `receive observation - compute step - send observation` execution loop. A first release for testing is expected in Q4 2022, then two types of typical application will be demonstrated: co-simulation between the Plasma Control System Simulation Platform (PCSSP) simulink models and IMAS Python actors, and the separation of MPI actor from existing Python workflow to avoid restarts at each iteration.


## Access-Layer version 5 {#AL5}

Now that we have announced a feature freeze for Access-Layer 4 (see [#AL4.11.0]) we will focus on completing the development and preparing the documentation for the
first release of Access-Layer 5 (see [develop5](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Fheads%2Fdevelop5) branch and related pull-requests).
The following major changes are expected to be part in the future `5.0.0` targeted by the end of the year:

- a simpler and more flexible API to open data sources through a URI (the legacy API with `shot/run` and `user/database/version` will be kept for keeping some level of backward compatibility),
- a renaming of library and pkg-config files to streamline the makefiles, especially in Fortran (no vendor specific names but a single `al-fortran` --> will require minor adaptation of code's makefile),
- a new layout to store MDSplus files with a single data-entry per folder (as for HDF5) which will allow to remove historical limitations in shot and run numbers (when legacy pulse identifiers are being used).



# SDCC news (ITER's Scientific Data and Computing Center)

## Compilation speed with GPFS (especially on Bamboo)

As raised by several code developers from various groups, the compilation times were found to be slow on SDCC since we migrated from CentOS7 to CentOS8. After several months of investigation, a solution has been found by installing the Spectrum Scale client version 5.1.3.1 (done on July 20), allowing compilation jobs to finish between 1.5 to 3 times faster. Many thanks for the efforts from the SDCC team and the relentless reporting and testing from developers of the community.

> **Note**: this upgrade is not yet available on the login nodes, and will be installed at the next network maintenance scheduled by the end of August.


## New procedure to access software repositories

In order to streamline the access to software repositories, a new procedure has been implemented by IT and put in production since August 2 2022.
This is now all done through IT's [Service Desk](https://jira.iter.org/servicedesk/customer/portal/1) portal, you will find under the [User Accounts](https://jira.iter.org/servicedesk/customer/portal/1/group/3) group a special [Request page](https://jira.iter.org/servicedesk/customer/portal/1/create/257) for asking access to various IMAS software repositories hosted on ITER's Git. 



# Events and opportunities

## HDF5 European User Group meeting

Co-hosted by ITER's Control Division and the HDFgroup, HDF5 European users and developers have gathered at IO from May 31 to June 2. As HDF5 is one of the available storage backend in IMAS and the primary data storage solution for CODAC, we were particularly interested in hearing about experiences from other communities as well as learning about new tools, ongoing developments and future plans. More information and all talks are available at [www.hdfgroup.org/hug/europeanhug22/](https://www.hdfgroup.org/hug/europeanhug22/).

We were particularly interested in by [H5web](https://h5web.panosc.eu/), a slick solution to browse and plot HDF5 data. We made early tests with our IDS data and while it currently lacks the understanding of the Data-Dictionary metadata, the h5web Jupyter-Lab extension already allows for quick browsing and visualizing (plots in 1D and 2D, including slicing for data in greater dimensions) of IMAS datasets stored in HDF5, as shown in the image below. 
![jupyterlab_h5web_extension](./img/jupyterlab_h5web_equil.png)


## Opportunities to work at the ITER Organization on IMAS

Within the [new ITER postdoctoral program](https://www.iter.org/education/international/otherpostdoctoral), two projects are currently open for applicants
until August 31: one on plasma boundary modelling and the other one on equilibrium reconstructions. More information and opportunities can be found at
[iter.org/jobs](https://www.iter.org/jobs).




# Staying in touch

- Without an ITER account: you can exchange with the user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-oqqbwz9v-R6vthSQuZFld75fwF45BCg))
- With an [ITER account](https://www.iter.org/accountcreation): you can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server.
- Participating in the newsletters: if you want to share with the community work and results you have been working on in IMAS, or if you have general comments on this newsletter content and format, do not hesitate to contact us at [imas-support@iter.org](mailto:imas-support@iter.org). 

The next newsletter is scheduled for this fall.
