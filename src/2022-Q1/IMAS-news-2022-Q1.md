---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #1
date: April 2022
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

As the last Integrated Modelling Expert Group meeting in January 2022 (IMEG) recommended that information on news and updates on IMAS shall be more widely distributed to the integrated modelling community among the ITER members, it was agreed that a quarterly IMAS newsletter will be sent to all members of the IMAS group. This is the first one of these newsletters, which comes in complement to information available in the [Confluence pages](https://imas.iter.org) as well as announcements on the [imasusers' Slack](https://imasusers.slack.com). The Source for all Newsletters will be stored in the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) repository, so they can be accessed at any time and to ease contributions from the community. 


# Latest IMAS software releases

## Data-Dictionary

Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table to obtain motivations and more information about these changes, with links to relevant JIRA trackers and Bitbucket pull requests.

> **Note**: The definition of physics constants was removed from the Data-Dictionary repository in tag [3.35.0](#DD3.35.0), consequently, starting from this 3.35.0 version the Data-Dictionary **requires** Access-Layer version to be [4.10.0](#AL4.10.0) or above.


### [3.36.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.36.0) {#DD3.36.0}

This version was released on April 8 2022. It modifies the [`gas_injection`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.36.0/gas_injection.html) and [`spectrometer_x_rays`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.36.0/spectrometer_x_ray_crystal.html) IDSs. It also extends the `ggd` structure with a new geometry_2d node for describing high order finite elements parameters. More information and example on how to use this new `ggd` node can be found in the updated [GGD guide](https://confluence.iter.org/download/attachments/178133297/GGDguide.pdf). On top, it adds `magnetic_axis` as an optional `ggd` grid subset and introduces the notion of _standard deviation_ for error bar nodes in IDSs, which now reads (can be found at the top of each IDS documentation):

_By convention, only the upper error node should be filled in case of symmetrical error bars. The upper and lower errors are absolute and defined positive, and represent one standard deviation of the data. The effective values of the data (within one standard deviation) will be within the interval `[data-data_error_lower,data+data_error_upper]`. Thus whatever the sign of `data`, `data_error_lower` relates to the lower bound and `data_error_upper` to the upper bound of the error bar interval._

A full description of all IDSs in this version can be found in the [html description](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.36.0/html_documentation.html) of the Data Dictionary.


### [3.35.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.35.0) {#DD3.35.0}

This version was released on February 11 2022. It brings extensions to the following IDSs: [`distributions`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/distributions.html), [`pulse_schedule`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/pulse_schedule.html), [`pf_active`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/pf_active.html), [`pf_passive`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/pf_passive.html), [`spectrometer_x_crystal`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/spectrometer_x_ray_crystal.html), [`hard_x_rays`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/hard_x_rays.html), [`soft_x_rays`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/soft_x_rays.html) and [`camera_ir`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/camera_ir.html). In addition, it introduces a new [`camera_x_rays`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/camera_x_rays.html) IDS and marks the [`summary`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/summary.html) IDS node `local/divertor_plate` obsolescent (replaced by `local/divertor_target`).

Other metadata fixes and improvements:

- Remove a superfluous unit in summary gas injection rates
- Fix Non-Backward-compatible-Change (NBC) tag for `langmuir_probes` (allowing reading data from versions before a name change in 3.30.0)
- Explicitly store the COCOS convention followed by the Data-Dictionary (in `<cocos>` tag next to the `<version>` tag in `IDSDef.xml`)
- Remove the definition of the physical constants 

A full description of all IDSs in this version can be found in the [html description](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.35.0/html_documentation.html) of the Data Dictionary.


## Access-Layer

A slightly updated version of the Access-Layer User Guide [v1.6](https://user.iter.org/?uid=YSQENW&action=get_document) is now available. In addition, all notes for the latest Access-Layer releases, with links to relevant JIRA trackers being addressed can be found [here](https://confluence.iter.org/display/IMP/Access+Layer).

> **Note**: This release does not build `imas-constants` modules anymore. If your code is using it, consider replacing this deprecated library with the simpler and self-contained [Fundamental-Constants](#fundcst).


### [4.10.1](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.10.1) {#AL4.10.1}

This version was released on April 12 2022, as a patch of [4.10.0](#AL4.10.0). It fixes a bug in the HDF5 backend's handling of the array of structures as well as a missing context operation in the low-level. It also removes the console warning when adding a slice into an empty IDS in the data entry, and improves compatibility with MDS+ >= 7.128.1.

### [4.10.0](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.10.0) {#AL4.10.0}

This version was released on February 11 2022. All language interfaces now raise a warning when asked to store data in obsolescent fields of the IDSs. MDS+ backend introduces tensorization of arrays of structure (to benefit from this performance improvement you need to write the data with this version of the AL) and fixes a performance regression introduced in 4.9.0 (full get with many slices). It also fixes some issues with linear interpolation of slices and memory leaks in the C++ interface usage of Blitz++. Lastly, the `Context` classes were slightly modified (only impacts developers directly calling the low-level API).

> **Note**: Due to the introduction of tensorized dynamic arrays of structures, the MDS+ backend bumps its minor compatibility version number (from `1.0` to `1.1`). This means that **it can read data written from files written with previous versions, but writing back to these old files with this newer version is not allowed**. If you need to extend old files with new data points, consider migrating the files to the newer format first by using the `idscp` command.


## [Fundamental-Constants 0.1.0](https://git.iter.org/projects/IMAS/repos/fundamental-constants/browse/README.md) {#fundcst}

Fundamental-Constants is a new lightweight and header-only library to bring physical constants like [CODATA](https://physics.nist.gov/cuu/Constants/index.html) from a unique and controlled source. It replaces `imas-constants` and brings the following benefits:

- It is Data-Dictionary and Access-Layer agnostic
- Being header-only (C/C++ and Fortran) it is low maintenance
- Code developers using this library have full control of the version of CODATA they are using, keeping provenance explicitly in the source code itself

While it can be used alongside any other versions of Data-Dictionary and Access-Layer, it becomes a mandatory dependency of some IMAS libraries such as AMNS and LIBBDS if used with `Data-Dictionary >= 3.35.0` or `Access-Layer >= 4.10.0`. These libraries have already been patched accordingly.


## [iWrap 0.4.1](https://git.iter.org/projects/IMEX/repos/iwrap/browse?at=refs%2Ftags%2F0.4.1) {#iWrap0.4.1}

The `iWrap` software is a new tool to prepare standardized IMAS actors from codes that have an IDS interface and are written natively in Fortran or C++. This is a replacement for [FC2K](https://git.iter.org/projects/IMEX/repos/fc2k) and aims at providing a more flexible, extendable and maintainable platform.

> **Note**: Existing codes already working as FC2K IMAS actors can be modified to be compatible with iWrap if they respect the following rules
>
> - Only IDS data are allowed as input / output;
> - An error code / message is always returned;
> - Fortran subroutines shall be declared in modules.

The description of the code and actor is done in a more human-readable and standardized YAML format for `iWrap`, which allows to write it directly without going through the GUI. In the latest `0.4.1` version, `iWrap` can generate Python actors which are expecting IDS data as traditional static structures, but work is ongoing to allow dynamic containers through [HDC](https://repo.tok.ipp.cas.cz/compass-tokamak/HDC).
Another difference with `FC2K` is the interface of the generated Python actors, which mean existing workflows will need to be adapted. This work has been done successfully for the H&CD Python workflow, and others are currently underway.

For more information on `iWrap`, please refer to its [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/index.html). While this is not yet version `1.0`, it already provides the same level of functionalities as FC2K for Python actors and developers are encouraged to start using it since it is not planned to develop `FC2K` further.


## [Waveform-Cooker 1.0.1](https://git.iter.org/projects/IMEX/repos/waveform-cooker/browse?at=refs%2Ftags%2F1.0.1) {#WCOOK1.0.1}

The purpose of this new Python tool is to help users to add dynamic data on top of static quantities obtained from the Machine Description IDSs read from the `ITER_MD` database. Users can configure dynamic data for one or several time slices and can configure different time resolutions for each dynamic variable. It contains a list of preset values for specific heating systems on ITER, directly pointing to data entries within the `ITER_MD` database.



## IDStools

As this Python toolbox contains free contributions of many developers from the community and tries to tackle a wide variety of needs, it historically lacks uniform command-line interfaces (CLI) and documentation. We plan this year to go towards a version `2.0` in which we will propose contribution guidelines, rules for CLIs and a central page for listing and briefly describing all available tools and commands.


### [1.12.0](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=refs%2Ftags%2F1.12.0) {#IDSTOOLS1.12.0}

This version was released on April 6 2022. It contains improvements and fixes bugs in visualisation scripts for EC, fixes a bug introduced in [1.11.0]{#IDSTOOLS1.11.0} in `ids_compo` and brings improved output from `md_summary` and `scenario_summary`. New tools have been added to manage ITER's database of disruption simulations:

- `create_db_entry_disruption` to create the meta-data which will come together with the IDS data
- `disruption_summary` to list and query simulations from the disruption simulation database


### [1.11.0](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=refs%2Ftags%2F1.11.0) {#IDSTOOLS1.11.0}

This version was released on February 11 2022. It fixes `scenplot` rendering issues with `matplotlib >= 3.x`, adds support for occurrences in `idscp`, extends `kinplot` to take edge data into account if available, extends ids_compo to take into account core and edge impurities and allows IDSDef module to get the cocos metadata added to the Data-Dictionary. Two new tools have been added:

- `svplot` to visualise the spectrum from the `spectrometer_visible` IDS
- `ids_resampling` to store IDSs at different a different timebase sampling rate



# Ongoing developments

## Simulation Database Management 

[SimDB](https://git.iter.org/projects/IMEX/repos/simdb) is a Python-based tool for managing IMAS simulations and is now available for testing. It is composed of a light command-line client to handle local simulations of a given user, and a server to manage and distribute simulations from various data providers. Among other features, SimDB will allow to:

- Automatically extract meta-data from simulation results that are in IDS format (`summary` and `dataset_description`);
- Attribute a UUID to registered simulations so they can be uniquely referred to;
- Apply a range of validation rules (per server);
- Manage the status of simulations;
- Perform queries to identify simulations corresponding to given criteria

Queries to SimDB servers will also be possible through a user-friendly web-based [Dashboard](https://git.iter.org/projects/IMEX/repos/simdb-dashboard). All information on SimDB `0.6.0` and its Dashboard `0.1.0`, including user documentation and tutorial material can be found in [confluence](https://confluence.iter.org/pages/viewpage.action?pageId=355250107). Test versions of the client, server and dashboard have been installed on SDCC so you can start to familiarize yourself with it. The plan is that it will come into production when Access-Layer version `5` will be released, introducing the necessary URI-based API to locate data entries. By the end of the year, SimDB will become the main tool to handle ITER public scenario data. 


## Modelling and inference with Minerva 

The [Minerva](https://minerva-doc.iter.org) scientific modelling and inference system from Seed eScience Research Ltd is a platform for building large scale scientific models and performing corresponding inference using those models. After the installation of the platform on SDCC (`module load Minerva`) and while IO personnel are being trained its use, work is ongoing to develop models for various ITER diagnostics. This joint effort between Seed eSience Research and both Science and Diagnostics divisions at the ITER Organization has motivated the refinement of several diagnostic IDSs. General documentation on the Minerva is accessible at [https://minerva-doc.iter.org](https://minerva-doc.iter.org) and more information on specific ITER diagnostic models will be coming soon.




# SDCC news (ITER's Scientific Data and Computing Center)

## Completed migration to CentOS8

Migration from CentOS7 to CentOS8 is now complete: only one login node (`hpc-login.iter.org`) and 3 batch nodes (partition `gen9_ib`) remain on the previous version of the operating system and with software compiled with 2018a toolchain. All other nodes are running CentOS8 (partitions `gen9_ib_centos8` and `gen10_ib`) and have software installed using the 2020b toolchain. Linux Bamboo agents for Continuous Integration are also using the same CentOS8 and 2020b toolchains. 

> **Note**: [Environment modules](https://modules.readthedocs.io) have been upgraded from `4.1.4` to `4.5.2` to fix a bug when the terminal window is too narrow. The new version is slightly more verbose, and by default does not allow to unload modules if they have dependencies on other modules loaded in your environment. This unloading can be enforced by using the `-f` option.


## Splitting of IMAS module per toolchain

To slowly introduce environments that are more consistent with a particular toolchain (historically the Access-Layer could provide Fortran libraries for multiple compilers within the same install), the IMAS modules on SDCC are now installed in three flavours:

- the `foss` toolchain with IntelMPI (e.g. `IMAS/3.35.0-4.10.0-foss-2020b`)
- the `intel` toolchain with OpenMPI (e.g. `IMAS/3.35.0-4.10.0-intel-2020b`)
- the legacy-compatible version, which is mostly `intel` toolchain based but also adds other Fortran compilers libraries for `GCC`, `NVHPC` and `NAGfor` (e.g. `IMAS/3.35.0-4.10.0-2020b`)


## Updated documentation for newcomers

The [Getting Started](https://confluence.iter.org/display/IMP/Getting+Started) page from [imas.iter.org](https://imas.iter.org) has been completely re-written to help newcomers from their first connection to SDCC to more advanced topics such as the generation of IMAS actors and the addition of waveforms to static machine description IDSs using the simple [Waveform-Cooker](#WCOOK1.0.1) tool. 


# Events and opportunities

## Opportunities to work at the ITER Organization on IMAS

A new IO staff position has been posted for a scientist to coordinate and lead the development of robust high-performance data interpretation workflows that will compose ITER's experimental data processing pipelines. All details for this job offer can be found [here](https://career5.successfactors.eu/career?career_ns=job_listing&company=ITER&navBarLevel=JOB_SEARCH&rcm_site_locale=en_GB&career_job_req_id=6162).

In addition, a [new ITER postdoctoral program](https://www.iter.org/education/international/otherpostdoctoral) was agreed upon and will increase the opportunities for young researchers to participate directly in the ITER project. Fellowships will be posted online from April directly at [iter.org/jobs](https://www.iter.org/jobs).

And now that most COVID-related restrictions are lifted, researchers planning relevant activities in IMAS and willing to spend some time at ITER are invited to consider the Visiting Researcher scheme (VR). This agreement allows an employee from an entity of a Domestic Agency to be sent by her/his employer to undertake specific research activities directly at the ITER Organization. 



# Staying in touch

- Without an ITER account: you can exchange with the user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-oqqbwz9v-R6vthSQuZFld75fwF45BCg))
- With an [ITER account](https://www.iter.org/accountcreation): you can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server.
- Participating in the newsletters: if you want to share with the community work and results you have been working on in IMAS, or if you have general comments on this newsletter content and format, do not hesitate to contact us at [imas-support@iter.org](mailto:imas-support@iter.org). 

In the next newsletter (this summer), we will present early work on a new type of IMAS actor that can retain the code's internal state during a simulation.
