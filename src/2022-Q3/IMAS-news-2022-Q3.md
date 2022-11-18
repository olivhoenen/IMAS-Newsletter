---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #3
date: November 2022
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

This is the third IMAS newsletter, which comes in complement to information available in the [Confluence pages](https://imas.iter.org) as well as announcements on the [imasusers' Slack](https://imasusers.slack.com). You can find all previous newsletters [here](https://confluence.iter.org/display/IMP/IMAS+Newsletter). From discussions we had recently with several persons, it appears that some may not be aware or recipient of this newsletter, or may skip the reading due to a lack of time, interest or understanding of its scope. Do not hesistate to contact us at [imas-support@iter.org](mailto:imas-support@iter.org) if you are aware of colleagues not receiving this newsletter and feel free to forward it to whoever may be interested. In order to ease the reading and access to the relevant information, we are also add to both the email and in confluence the table of content for each newsletter, as well as the estimated reading time for each section.

On another note, we are very happy to announce that the IMAS Support Framework Contract has been finally signed with two consortia from the EU and one in the US. The first task orders have been prepared and we are looking forward to work with and benefit from the expertise of the selected tenderers to improve IMAS performance and capabilties.



# Latest IMAS software releases

## Data-Dictionary

Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table to obtain motivations and more information about these changes, with links to relevant JIRA trackers and Bitbucket pull requests.

> **Reminders**:
1. The definition of physics constants was removed from the Data-Dictionary repository in tag 3.35.0, consequently, starting from this version the Data-Dictionary **requires** Access-Layer version to be 4.10.0 or above.
2. The document [ITER_D_7TD5Z3](https://user.iter.org/default.aspx?uid=7TD5Z3) describes the new procedure to be followed in DD Pull-Requests, both for submitters and reviewers.


### [3.38.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.38.0)

This version was released on ... November 2022.

A full description of all IDSs in this version can be found in the [html description](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.0/html_documentation.html) of the Data Dictionary.


### [3.37.1](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.37.1)

This version was released on 5 October 2022. This is a micro release with a single small patch correcting a typo in the name of a field in the [`pulse_schedule`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.1/pulse_schedule.html) IDS. It was the occasion to practice a hotfix workflow in order to reduce time to delivery for such kind of releases.

A full description of all IDSs in this version can be found in the [html description](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.37.1/html_documentation.html) of the Data Dictionary.



## Access-Layer

Release notes for the Access-Layer, including links to relevant JIRA trackers being addressed, can be found [here](https://confluence.iter.org/display/IMP/Access+Layer).

> **Reminder**: `4.11.x` is now frozen in terms of features, only bug fixes are being added in this branch. New features will be available only in the upcoming version 5.

### [4.11.1](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.1)

This version was released on 10 November 2022. It corrects a couple of bugs linked with linear interpolation when reading slices:

- in MDSplus backend when facing an empty array of structure (AoS) element
- in HDF5 when reading a string from a dynamic AoS (obviously string data can't be interpolated, but now the string value is kept in case it was the same in the two neighboring slices)

It also applies a fix for UDA request for reading HDF5 backend data and correct a few minor build and install issues (UDA and Python with `setuptools .= 62.1.0`).


### Access-Layer version 5 

While we are getting closer to a first release of AL5, we intend we install a beta release on SDCC for early tests and feedback.
Current status of the [develop5](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Fheads%2Fdevelop5) is the following:

| Feature | Description | Status |
| ------- | ----------- | ------ |
| URI API | A simpler and more flexible way to locate IMAS data sources. The data-entry open API takes this string as argument (the legacy API with `shot/run` and `user/database/version` is kept for backward compatibility). The low-level `DataEntryContext` class now stores the parsed URI, and the conversion from _legacy-query_ URI into a _path-query_ URI is done in the low-level: this simplifies the file-based backends implementation as they simply have to deal with the _path_ | done |
| MDSplus file layout | As a consequence to the unified _path_ to data-entry folder policy chosen with the URI API, we take this opportunity to change MDSplus files organization from `database/version/0..9/datafile_for_shot_run*` into `database/version/shot/run/datafile`. A script is added to make existing databases compatible with the new layout (it simply creates the necessary folders layout and symbolic links from datafile -> datafile_for_shot_run) | done |
| Lib renaming | Some libraries and associated pkg-config files are being renamed to avoid vendor-specific references (e.g Fortran library is renamed as `al-fortran`) | done |
| Python packaging | To standardize the Python interface code, we removed the legacy `imas.py` dispatcher (benefit was unclear and it relied on module which will be deprecated in coming version of Python) and based the build on `setup.py` (much simplified Makefiles are still there for direct compatibility with Installer) | done |
| UDA backend | Implementation of the new DataEntryContext URI management in UDA backend, as well as improved implementation (code reliability/stability, serialization, batch requests to improve performances, ...) | in progress |
| Add plugin middle-layer | ... | in progress |
| Code cleaning | Removal of deprecated API (e.g old Python before introduction of `DBEntry`, ...) | todo |



## Viz [2.6.0](https://git.iter.org/projects/VIS/repos/viz/browse?at=refs%2Ftags%2F2.6.0)

This version was released on 15 November 2022. ...


## Waveform-cooker (1.3.0?)

...


## FC2K (4.14.2/3?)

...


## IDStools [1.13.1](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=refs%2Ftags%2F1.13.1)

This version was released on 22 September 2022. ...




# Ongoing developments

## Visualization of TIARA meshes and GGD quantities in ParaView

TIARA is a field aligned grid generator. Although the source has been available for some time, we have made available the first public release ([0.1.0](https://git.iter.org/projects/BND/repos/tiara/browse?at=refs%2Ftags%2F0.1.0)) as a module. It is now possible to visualize and interact with mesh created in TIARA directly in ParaView.

![TIARA mesh visualization in ParaView](TIARA.jpg "Default TIARA mesh example"){width=95%}

Grid Gemometry Data (GGD) is a way to store in an IDS different quantities that are defined in a grid mesh. We have made available the first public release ([0.1.0](https://git.iter.org/projects/IMEX/repos/ggd-vtk/browse?at=refs%2Ftags%2F0.1.0)) of a ParaView plugin called GGD-VTK that exposes GGD readers and GGD Writers for use in the ParaView pipeline. We are actively extending this module to also allow to convert GGD data between an IDS and VTK.

![Visualizing electron density from the Edge Profiles IDS in ParaView](GGD.png "Electron density from the Edge Profiles IDS"){width=95%}

When GGD-VTK is used with TIARA, it makes it possible to directly export the TIARA meshes to a GGD structure in IDS using ParaView.


## Tests of CernVMFS as a new way to access IMAS software and data

...


## Prototyping and early work on the ITER data processing chain using synthetic data

...


## UDA

...



# SDCC news (ITER's Scientific Data and Computing Center)

## Simplified procedure: the IMAS cooperation agreement

...


## System stability and slow response of the filesystem

...
=> quota will be introduced on login nodes soon






# Events and opportunities

## 14th IMEG

...


## New regular online meetings

=> for news, user feedback and support, different slots for DD and AL  (from first TOs in FWC), dedicated times for eastern and western timezones



## Working on IMAS at the ITER Organization

=> internship session
=> IPA





# Staying in touch

- Without an ITER account: you can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-oqqbwz9v-R6vthSQuZFld75fwF45BCg))
- With an [ITER account](https://www.iter.org/accountcreation): you can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server.
- In case you want to share your contributions in IMAS with the rest of the community (user's stories, published results, news and milestones on ongoing developments) please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to `develop` when ready.

The next newsletter will come out end of Q1 2023.
