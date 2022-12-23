---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #3
date: December 2022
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

This is the third IMAS newsletter, which comes in complement to information available in the [Confluence pages](https://imas.iter.org) as well as announcements on the [imasusers' Slack](https://imasusers.slack.com). You can find all previous newsletters [here](https://confluence.iter.org/display/IMP/IMAS+Newsletter). From discussions we had recently with several persons, it appears that some may not be aware or recipient of this newsletter, or may skip the reading due to a lack of time, interest or understanding of its scope. Do not hesistate to contact us at [imas-support@iter.org](mailto:imas-support@iter.org) if you are aware of colleagues not receiving this newsletter and feel free to forward it to whoever may be interested. In order to ease the reading and access to the relevant information, we also add to both the email and in confluence the table of content for each newsletter as well as the estimated reading time.

On a different note, we are very happy to announce that the IMAS Support Framework Contract has been finally signed between IO and three consortia: two from EU and one from US. The first task orders have been prepared and the work will start very soon. We are looking forward to working with, and benefitting from, the expertise of the selected tenderers to improve IMAS capabilties, stability and performance.

And because this is the last newsletter of the year: we wish to all of you a happy and successful year 2023 with IMAS. 



# Latest IMAS software releases

## Data-Dictionary

Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table to obtain motivations and more information about these changes, with links to relevant JIRA trackers and Bitbucket pull requests.

> **Reminders**:
1. The definition of physics constants was removed from the Data-Dictionary repository in tag 3.35.0, consequently, starting from this version the Data-Dictionary **requires** Access-Layer version to be 4.10.0 or above.
2. The document [ITER_D_7TD5Z3](https://user.iter.org/default.aspx?uid=7TD5Z3) describes the new procedure to be followed in DD Pull-Requests, both for submitters and reviewers.


### [3.38.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.38.0)

This version was released on 21 December 2022. It brings extensions to the following IDSs: [`equilibrium`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/equilibrium.html), [`edge_profiles`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/edge_profiles.html), [`edge_sources`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/edge_sources.html), [`edge_transport`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/edge_profiles.html), [`wall`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/wall.html) and [`summary`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/summary.html).
It refactors geometry matrices in the [`camera_visible`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/camera_visible.html) and [`spectrometer_visible`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/spectrometer_visible.html) IDSs, corrects some units in the [`distributions`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/distributions.html) IDS and introduces the new [`plasma_initiation`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/plasma_initiation.html) that describes early phases of the plasma before formation of an equilibrium.
It also adds the description of the [IDS path syntax](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/utilities/IDS-path-syntax.md) that can be used in the `provenance` structure and in `grid_ggd` for reference to another grid.
Finally, it is now possible to install the Data-Dictionary standalone as a Python package with pip.

A full description of all IDSs in this version can be found in the [html description](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/html_documentation.html) of the Data Dictionary.

### [3.37.2](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.37.2)

This version was released on 24 November 2022. It contains a single patch to increase the size `coherent_waves` array of structure in the [`waves`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.2/waves.html) IDS.

### [3.37.1](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.37.1)

This version was released on 5 October 2022. It contains a single patch correcting a typo in a field name of the [`pulse_schedule`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.1/pulse_schedule.html) IDS. It was the occasion to practice a hotfix workflow to speed-up to the time to delivery for such kind of releases.


## Access-Layer

Release notes for the Access-Layer, including links to relevant JIRA trackers being addressed, can be found [here](https://confluence.iter.org/display/IMP/Access+Layer).

> **Reminder**: `4.11.x` is now frozen, only bug fixes are being added in this branch and new features will be available only in the upcoming version 5.

### [4.11.1](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.1)

This version was released on 10 November 2022. It corrects a couple of bugs linked with linear interpolation when reading slices:

- in MDSplus backend when facing an empty array of structure (AoS) element
- in HDF5 when reading a string from a dynamic AoS (obviously string data can't be interpolated, but now the string value is kept in case it was the same in the two neighboring slices)

It also applies a fix for UDA request for reading HDF5 backend data and correct a few minor build and install issues (UDA and Python with `setuptools .= 62.1.0`).


## Viz [2.6.1](https://git.iter.org/projects/VIS/repos/viz/browse?at=refs%2Ftags%2F2.6.1)

This version was released originally on 29 November 2022. It adds a new plugin to rapidly plot 1D profiles available in some IDSs (introduced in 2.6.0 but corrected and improved in 2.6.1), allows now to select a single slice to be read, improves the time/coordinate1 display value when using sliders with several plots and the responsiveness of the database browser. It also fixes the following bugs:

- `ggd_ignore` not properly taken into account;
- broken configuration menu in presence of error bars;
- import issues with PyQtGraph 0.13.1.

Updated documentation is available [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/VIZ-doc/index.html).


## FC2K [4.14.2](https://git.iter.org/projects/IMEX/repos/fc2k/browse?at=refs%2Ftags%2F4.14.2)

FC2K is still being used by several application developers in the community, who are pushing minor changes occasionally. 
This patch release contains several of them: it corrects several issues with C++ codes (headers for openmp cases, string handling 
for code parameters), it adds new checks for input time comparison and update some site-specific configurations.


## UDA [2.6.0](https://github.com/ukaea/UDA/releases/tag/2.6.0)

This version was released on 30 November 2022. See [release notes](https://github.com/ukaea/UDA/releases/tag/2.6.0) for more information.
Note that UDA was made open source by UKAEA a few months ago (under an [Apache-2.0](https://github.com/ukaea/UDA/blob/main/LICENCE.txt)
license), so from now on it is maintained in the public github repository and not on ITER's Bitbucket git server anymore.


## And also...

- IDStools [1.13.1](https://git.iter.org/projects/IMAS/repos/idstools/pull-requests/155/overview)
- iWrap [0.5.1](https://git.iter.org/projects/IMEX/repos/iwrap/pull-requests/80/overview)
- Waveform-cooker [1.3.0](https://git.iter.org/projects/IMEX/repos/waveform-cooker/pull-requests/12/overview)
- SimDB [0.7.2](https://git.iter.org/projects/IMEX/repos/simdb/pull-requests/24/overview)



# Ongoing developments

## Visualization of TIARA meshes and GGD quantities in ParaView

TIARA is a field aligned grid generator. Although the source has been available for some time, we have made available the first public release ([0.1.0](https://git.iter.org/projects/BND/repos/tiara/browse?at=refs%2Ftags%2F0.1.0)) as a module. It is now possible to visualize and interact with meshes created in TIARA directly in ParaView.

![TIARA mesh visualization in ParaView](TIARA.jpg "Default TIARA mesh example"){width=85%}

Generalized Grid Description (GGD) data are used within IDSs to store different quantities that are defined on a grid or mesh. We have made available the first public release ([0.1.0](https://git.iter.org/projects/IMEX/repos/ggd-vtk/browse?at=refs%2Ftags%2F0.1.0)) of a ParaView plugin called GGD-VTK that exposes GGD readers and GGD writers for use in the ParaView pipelines. We are actively extending this module to also allow converting IDS data represented using GGD data between an IDS and VTK.

![Visualizing Ar emissivity from the Radiation IDS in ParaView](ggd-vtk-paraview-radiation.png "Ar emissivity from the Radiation IDS"){width=60%}

When GGD-VTK is used with TIARA, it makes it possible to directly export the TIARA meshes to a GGD structure in IDS using ParaView.


## Access-Layer version 5 

While we are getting closer to a first release of AL5, we intend to install soon a beta release on the SDCC for early tests and feedback.
Current status of the [develop5](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Fheads%2Fdevelop5) is the following:

| Feature | Description | Status |
| :-----: | ----------- | :----: |
| URI API | The `open` API for data-entries now uses a URI string as argument instead of `backend`,`shot`,`run`,`user`,`database`,`version` (legacy version is kept for backward compatibility). The low-level `DataEntryContext` class stores the parsed URI and translates automatically legacy information into a single `path`, which simplifies greatly its use in file-based backends. | done |
| File layout | As a consequence of the unified usage of `path` to locate the folder of a given data-entry, MDSplus file organization is changed and will now encode `shot` and `run` (if specified) in sub-folders. A script is added to map existing databases into the new layout by creating the sub-folders and links to the data files. | done |
| Lib renaming | Some libraries and associated pkg-config files are being renamed to avoid vendor-specific references (e.g Fortran library is renamed as `al-fortran`). | done |
| Python packaging | To standardize the Python interface code, we removed the legacy `imas.py` dispatcher (benefit was unclear and it relied on module which will be deprecated in future releases of Python) and based the build on `setup.py` (much simplified Makefiles are still there for direct compatibility with Installer). | done |
| UDA backend | Implementation of the new DataEntryContext URI management in UDA backend, as well as improved implementation (code reliability/stability, serialization, batch requests to improve performances, ...). | in progress |
| Middle-layer | A new intermediate layer (in C++, shared by all high level API) that can attach plugins to given IDS or IDS nodes | under review |
| Code cleaning | Removal of deprecated API (e.g old Python before introduction of `DBEntry`, ...). | todo |


## Remote access to IMAS software and data with CernVM-FS 

While work is ongoing with Access-Layer 5 and the UDA backend to enable reliable remote access to IDS data, an alternate approach is currently being evaluated. 
It relies on [CernVM-FS](https://cernvm.cern.ch/fs/) to distributes IMAS software as well as ITER scenario data as available on the SDCC. Software and data are 
synchronized nightly to a CVMFS server currently installed at the IO. A client is distributed in a simple Docker image to allow its usage on 
most platforms (except on M/ARM-based MacOS for which issues have been reported). An archive with v4 of this client as well as instructions is available for 
download in [owncloud](https://owncloud.iter.org/index.php/f/34977131): to test, just unzip this file, follow instructions of the Readme file (an SDCC user 
account is currently required in this testing phase because of an ssh authentication step), and don't forget to tell us what you think of this approach (on Slack or 
by email at [imas-support@iter.org](mailto:imas-support@iter.org)). 



# SDCC news (ITER's Scientific Data and Computing Center)

## Simplified procedure: the IMAS cooperation agreement

In relationship with the [request form](https://jira.iter.org/servicedesk/customer/portal/1/create/257) that allows individuals to request access to 
various IMAS software repositories, a dedicated IMAS cooperation agreement (IMAS-CA) has been put in place by legal. Setting up such IMAS-CA is simpler and 
faster compared to other types of ITER CA and several labs have signed IMAS-CA already. Don't hesitate to get in touch with us at 
[imas-administration@iter.org](mailto:imas-administration@iter.org) if you want to set up such an IMAS-CA.


## System stability and slow response of the filesystem

As announced by IT recently, quotas and limits will be soon introduced on SDCC login nodes in order to improve the stability and responsiveness of the 
system for all its users. 






# Events and opportunities

## Uncertainty quantification with IMAS 

While attending a meeting organized by one of the EUROfusion's task for Theory Simulation, Verification and Validation (TSVV11)
we had a presentation of [Duqtools](https://github.com/duqtools/duqtools), a python program for large scale uncertainty quantification of IMAS data.
Look at what the developers of the have to say about it:

> One of the bottlenecks for large scale uncertainty quantification of IMAS data is that setting up simulation runs involves many manual steps.
> This often makes it a tedious and error-prone process. _Duqtools_ is an open-source Python program that aims to solve this problem, by giving users
> a standardized workflow. _Duqtools_ supports the IDS data directory and aims to work with a wide range of IMAS data for fusion research.
> _Duqtools_ can:
>  
> - Set up 100s of simulation runs from a single template
> - Launch standard sets of sensitivity tests with minimal programming
> - Do batch job submission and status tracking
> - Compare and visualize 100s of simulations in one overview
> - Display simulation results as confidence ranges and distributions
>  
> *Duqtools* is part of a project between [DIFFER](https://www.differ.nl/) and the [Netherlands eScience Center](https://www.esciencecenter.nl/).
> We have been working on the program since May 2022, and recently released a first version. The tool is under active development, and we welcome
> you to try it out. If you're trying _duqtools_ with your data, your experience, questions, bugs you encountered, and suggestions for improvement
> are important to the success of the project. For more information, check out the following links:
>  
> - Documentation: <https://duqtools.readthedocs.io>
> - Source code: <https://github.com/duqtools/duqtools>

![Duqtools dashboard to visualize and merge 10s to 100s of data sets](duqtools-dashboard.png){width=70%}




## Working on IMAS at the ITER Organization

This year's internship program has started at the ITER Organization. Deadline for students applications is 1 January for internship that
could start during the first quarter of the year, or 15 February otherwise. You will find all informations in this
[page](https://www.iter.org/jobs/internships). Don't hesitate to distribute this widely around you.



# Staying in touch

- Without an ITER account: you can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-oqqbwz9v-R6vthSQuZFld75fwF45BCg))
- With an [ITER account](https://www.iter.org/accountcreation): you can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server. (Subject to being covered by a suitable IMAS-CA, see above.)
- In case you want to share your contributions in IMAS with the rest of the community (user's stories, published results, news and milestones on ongoing developments) please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to `develop` when ready.

The next newsletter will come out end of Q1 2023.
