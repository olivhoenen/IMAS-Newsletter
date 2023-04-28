---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #4
date: April 2023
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

This is the fourth IMAS newsletter, which comes in complement to information available in the [Confluence pages](https://imas.iter.org) as well as announcements on the [imasusers' Slack](https://imasusers.slack.com). You can find all previous newsletters [here](https://confluence.iter.org/display/IMP/IMAS+Newsletter). 

As this is the first newsletter of the year, we would like to take the opportunity to acknowledge the valuable contributions, support and advice on IMAS from the members of the Integrated Modelling Expert Group (IMEG), which gathered for its annual meeting from 11 to 13 January at the ITER Organization HQ (with in-person participation, a first since 2019). Juhyung Kim chaired the meeting for the first time, replacing Sergei Medvedev: both are thanked for their continuous involvement in IMAS. After the meeting, the procedure [ITER_D_7TD5Z3](https://user.iter.org/default.aspx?uid=7TD5Z3) that formally describes the steps to be followed for Pull-Requests acting on the Data-Dictionary, both for submitters and reviewers, was amended to ensure a good balance between reaching consensus and representation of the ITER Members on new extensions.

Also worth highlighting in this preamble is the addition of the terms of the IMAS license (e.g. [License.md](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse/LICENSE.md?at=develop%2F3)) in some of the core software repositories. While this is _not yet_ the open-source licence asked for by many in the community, it clarifies the current terms of use and redistribution of the source code which were previously lacking.




# Latest IMAS software releases

## Data-Dictionary

Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table to obtain motivations and more information about these changes, with links to relevant JIRA trackers and Bitbucket pull requests.


### [3.38.1](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.38.1)

This version, released on 18 January 2023, modifies the [`neutron_diagnostic`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.1/neutron_diagnostic.html) IDS (including some structure renaming) and clarifies the definition of fluxes in [`edge_profiles`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.1/edge_profiles.html), [`edge_sources`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.1/edge_sources.html) and [`edge_transport`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.38.1/edge_transport.html).



## Access-Layer

Release notes for the Access-Layer, including links to relevant JIRA trackers, can be found [here](https://confluence.iter.org/display/IMP/Access+Layer).

> **Reminder**: `4.11.x` is now frozen. Only bug fixes are added in this branch, while new features will be available only in the upcoming version 5.

### [4.11.3](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.3) 

This version, released on 18 April 2023, fixes bugs in the slicing mechanism implemented in the HDF5 backend (for `PREVIOUS_INTERP` and `LINEAR_INTERP` when the requested time is outside of the known time interval). It also fixes minor bugs in the Fortran examples.

### [4.11.2](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.2)

This version, released on 5 April 2023, corrects a few memory leaks and bugs in HDF5, Memory and MDSplus backends. It also improves the performance of the HDF5 backend 
for some use cases. It fixes a bug in handling Non-Backward Compatible changes (NBC) implementation in Python and enables NBC transformations within partial get operations. 
The installation of the Python interface is now also compatible with recent Python releases, e.g. 3.10.8 and later. Finally, it fixes the ASCII serialization protocol implementation in Fortran when used in 
a multiprocessing environment and introduces the missing serialization API in Matlab and Java.


## UDA [2.7.0](https://github.com/ukaea/UDA/releases/tag/2.7.0)

This version, released on 19 March 2023, brings new serialization routines that use [Capnproto](https://github.com/capnproto/capnproto) 
(when the server compilation has the flag `-DENABLE_CAPNP=ON`), fixes SSL authentication and introduces a new C++ client.
The new UDA backend from Access-Layer 5 will rely on UDA >= 2.7.0.

See [release notes](https://github.com/ukaea/UDA/releases/tag/2.7.0) for more information.


## iWrap [0.7.0](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/index.html)

This version, released on 12 April 2023, improves the tool's packaging, versioning and installation.
It introduces the declaration of compliance with a given version of the Data-Dictionary as new mandatory information 
to be provided by the code developers. It extends both the recording and the access of static metadata. 
It also adds the ability to generate actor skeletons: this can be of interest for creating standard actors from Python native code.
Finally, it improves the discovery of additional plugins for actor generation (e.g. for MUSCLE3 actors, see below). 

> **iWrap-plugins-MUSCLE3**: a first iWrap plugin was released,  enabling the generation of MUSCLE3 actors from Python, C++ and Fortran codes.
> Specific documentation can be found [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/iWrap-plugins/MUSCLE3/index.html)



## IDStools [1.14.0](https://git.iter.org/projects/IMAS/repos/idstools/pull-requests/172/overview)

This version, released on 6 April 2023, adds the following tools:

- [`geqdsk2ids`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/eqdsk2ids) to convert gEQDSK files into equilibrium IDS
- [`validate_db_entry`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/validate_db_entry) to validate IDSs from a data-entry against a set of pre-defined rules (some of which can be found [here](https://git.iter.org/projects/IMAS/repos/idstools/browse/database_tools/validation_schemas/generic))
- [`db_converter.py`](https://git.iter.org/projects/IMAS/repos/idstools/browse/database_tools/db_converter.py) to convert an entire database into a different backend format
- [`db_extractor.py`](https://git.iter.org/projects/IMAS/repos/idstools/browse/database_tools/db_extractor.py) to read a given quantity from all data-entries inside a database
In addition, this release improves versioning and packaging, plotting of scripts such as [`ecray`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/ecray), [`svplot`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/svplot), [`hcd_waves_plot.py`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/hcd_waves_plot.py) and fixes support for `matplotlib >= 3.5` ([`scenplot`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/scenplot), [`kinplot`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/kinplot), [`pressureplot`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/pressureplot), [`rotationplot`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/rotationplot)).

> **Deprecation warning**: when introducing IDSs in HDF5 format in the ITER Machine Description database (see "SDCC news" section for more information), the meta-data description of each entry 
> has been updated in a non-backward compatible way. It means that [`md_summary`](https://git.iter.org/projects/IMAS/repos/idstools/browse/bin/md_summary) shall now be used in version `>= 1.14.0`. 
> A deprecation warning will be printed if you are using an older version. If you see such a message, please switch to a more recent version, e.g. with `module switch -f IDStools/1.14.0-intel-2020b` (selecting the correct toolchain as appropriate).

## And also...

- SimDB [0.8.0](https://git.iter.org/projects/IMEX/repos/simdb/pull-requests/24/overview)
- HCD [2.3.1](https://git.iter.org/projects/WF/repos/hcd/pull-requests/66/overview)
- WFtools [1.1.2](https://git.iter.org/projects/IMAS/repos/wftools/pull-requests/82/overview)
- Waveform-Cooker [1.3.3](https://git.iter.org/projects/IMEX/repos/waveform-cooker/pull-requests/19/overview)


# Ongoing developments

## Data-Dictionary version 4

Implementation of the `develop/4` branch has started, removing first the quantities and structures marked as obsolete. The status summary of each task is described in this [table](https://confluence.iter.org/display/IMP/Data+Dictionary+changes+for+major+version+4). In the coming month, we will install a rolling release onto the SDCC such that early tests can be performed incrementally.

## IDStools 2.0

A restructuring of IDStools has started in branch [develop2.0](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=refs%2Fheads%2Fdevelop2.0). The main idea is to more 
clearly separate the compute, plotting and UI aspects such that it can be reused more easily in scripts and other external Python applications (while the current scripts contain duplicated code which increases the maintenance effort). This redesign work is also the occasion to improve the functionalities and introduce missing documentation. 



# SDCC news (ITER's Scientific Data and Computing Center)

## Availability of databases in HDF5 format

As the HDF5 backend becomes more stable, performant and reliable, we are gradually converting data-entries from existing ITER databases into this format.

- Scenario DB (`ITER`): all (950+) active scenarios are now available in HDF5 as well as in MDSplus format, so you are free to choose your prefered version, 
- Machine Description DB (`ITER_MD`): some entries are only available in HDF5 (e.g. `camera_visible` with large ray transfer matrix, as MDSplus can't store individual fields above 2GB), so `md_summary` was updated accordingly to specify which backend is available for each data-entry.


## IMAS Cooperation Agreement 

As a reminder, access to IMAS repositories (through the [request form](https://jira.iter.org/servicedesk/customer/portal/1/create/257) as well as related systems (such as SDCC) now 
requires the prior signing of a Cooperation Agreement (IMAS CA) between the ITER Organization and your Home Institute (HI). Setting up such IMAS-CA is a lightweight procedure, and adding collaborators from other labs or companies to the annexes is easy. As this CA will be required to extend or create new ITER accounts requiring access to IMAS, please ensure that your HI has signed (or is in the process of signing) such a CA. The current list of CAs (already signed or being worked on) is available in [Confluence](https://confluence.iter.org/display/IMP/IMAS+Cooperation+Agreement).


## Limits on login nodes, new partition and disk usage

To improve the responsiveness and quality of service on the SDCC cluster for most users, IT has implemented the following changes on SDCC:

- on login nodes, 20% of RAM is reserved at all times for the system, thus reducing the amount of memory available for user processes (greedy user processes are killed first when this limit is reached). In addition, user processes are limited to 400% CPU and 64GB RAM maximum.
- a new SLURM partition (with 6 nodes) called `gen10_debug` has been added for short debug jobs. The wall time limit for jobs submitted on this partition is 30 minutes on up to 3 nodes (108 cores). 
Complete information on all partitions can be found on this [page](https://confluence.iter.org/display/SDCC/Cluster+-+System+Configuration#SLURM-Partitions). 
- disk usage on SDCC has increased and could soon become critical, so please remove unused files regularly.



# Events and opportunities

## Regular meetings on Data-Dictionary and Access-Layer

In relationship with the two first task orders (within the IMAS Framework Contract) on supporting the Data-Dictionary and the Access-Layer, 
a series of dedicated regular meetings have been scheduled alternating between morning and afternoon slots to allow IMAS users from all ITER Members to join. These meetings are the occasion to provide more recent updates (both fixes and new developments), gather feedback and discuss specific open points, including any issues or questions you may have and want to bring to the attention of the support group and the rest of the community.

The schedule, connection details, slides and notes from each meeting are available at [https://confluence.iter.org/display/IMP/Regular+IMAS+meetings](https://confluence.iter.org/display/IMP/Regular+IMAS+meetings). 
 

## MUSCLE3 actors training

The first training on the IMAS Persistent Actor Framework took place from 24 to 27 January at the ITER Organization. 
For many participants, this was the first interaction with [MUSCLE3](https://github.com/multiscale/muscle3), 
the multiscale coupling library that forms the basis of this framework. Quoting the training material about the benefits of an actor-based model coupling paradigm over integrating models in a single Python program or workflow system:

> - MUSCLE3 API available in Python, C++ and Fortran
>
>   - No need to implement the code anew
>   - No need to translate to Python
>
> - Modularity and declarative description of the coupling
>
>   - Swap out submodels without copying code
>
> - Better scalability and efficiency
>
>   - No restart/reload state from disk while running when the code wants to retain its state
>   - Peer-to-peer communication
>   - Improved resource management between actors

In case you missed this training, or if you want to review the material presented during the training, all slides and links 
from the training are available on this [confluence page](https://confluence.iter.org/pages/viewpage.action?pageId=437600798).

Since this training, several groups (at the IO and within the Members) are exploring how to best use this approach for a few selected applications.
This effort will lead to lessons learned and best practices, which we will gather and communicate before the end of the year in order to guide 
other developers in selecting the most suited approach for their applications. 


# Staying in touch

- Without an ITER account: you can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-oqqbwz9v-R6vthSQuZFld75fwF45BCg))
- With an [ITER account](https://www.iter.org/accountcreation): you can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server. (Subject to being covered by a suitable IMAS-CA, see above.)
- Please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) if you want to share your contributions in IMAS with the rest of the community (user's stories, published results, news and milestones on ongoing developments) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to `develop` when ready.

The next newsletter is scheduled for the summer.
