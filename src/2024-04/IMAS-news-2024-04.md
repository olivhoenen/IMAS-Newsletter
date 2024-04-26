---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #7
date: April 2024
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

This seventh IMAS newsletter comes in addition to information available in the [Confluence pages](https://imas.iter.org) as well as announcements on the [imasusers' Slack](https://imasusers.slack.com). You can find all previous newsletters [here](https://confluence.iter.org/display/IMP/IMAS+Newsletter).

This newsletter coincides with the first release of the Access Layer after its splitting into multiple repositories. While this should have very little impact on users, we hope that this change will improve its portability, flexibility and maintainability a lot in the long term. We would like to take this opportunity to thank all the developers who contributed to this effort and in particular Maarten Sebregts who implemented the new build system based on CMake. 

We hope that these developments will be made open source and openly accessible rapidly, but in the meantime, do not hesitate to contact us to establish an IMAS Cooperation Agreement and to [request access](https://jira.iter.org/servicedesk/customer/portal/1/create/257) to the various repositories at `git.iter.org`.




# Latest IMAS software releases


## Data Dictionary
_The Data Dictionary is the representation in XML (+ a small Python module) of all Interface Data Structures (IDSs) that compose the IMAS data model. It is the most important and least optional part of the IMAS infrastructure. Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table for more information about the changes described below and to find links to the relevant JIRA trackers and Bitbucket Pull Requests._

### [3.41.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.41.0)

This version was released on 7 December 2023 and it comes with the new Sphinx-based documentation pages, of which you can find the latest releases [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/latest.html). It introduces numerous new features:

- a menu to switch between versions, including the current [`develop/3`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/dev/index.html#/)
- a [migration guide](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/dev/generated/changelog/ids.html) that provides a summary of changes (new IDSs, additions, removals and renamings in existing IDSs) between the current version and any past version
- a [querying tool](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/dev/qt.html) that enables users to examine the descriptions, types, and coordinates of the DD
- an embedding of the [full GGD](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/dev/ggd_guide/doc.html) documentation

It also brings a new [`operational_instrumentation`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.41/generated/ids/operational_instrumentation.html) IDS describing sensors for mechanical displacement, acceleration and strains.

It extends the following IDSs:

- [`core_sources`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.41/generated/ids/core_sources.html#core_sources-source-profiles_1d-ion-particles_inside) adding the missing `particles_inside` and `power_inside` for ions
- [`equilibrium`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.41/generated/ids/equilibrium.html#equilibrium-time_slice-convergence-result) with a new identifier list to describe convergence result
- [`ece`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.41/generated/ids/ece.html#ece-channel-line_of_sight) with channel-specific line of sight
- [`interferometer`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.41/generated/ids/interferometer.html#interferometer-channel-n_e) with estimated `n_e` used by forward models

If modifies the following IDS (this __may require immediate action__ on codes that are using these structures):
- [`core_transport`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.41/generated/ids/core_transport.html#core-transport) with clarified IDS definition
- [`gyrokinetics_local`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.41/generated/ids/gyrokinetics_local.html) fixing coordinates
- [`neutron_diagnostic`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.41/generated/ids/neutron_diagnostic.html) with significant changes
- [`workflow`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.41/generated/ids/workflow.html#workflow-time_loop-workflow_cycle-component-time_interval) disambiguating `time_interval`

> **Compatibility note**: the removal of the _unique_ tag in all identifier tables in DD 3.41.0 requires a patch in Fortran API to generate properly the identifier library (please use `AL >= 4.11.9` or `>= 5.1.0`)


### [3.40.1](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.40.1)

This is a patch version released on 18 January 2024, which introduces back the `closed` flag that was removed from the `wall` IDS in version `3.40.0`.



## Access Layer
_The Access Layer library offers a multi-language API to read, write and manipulate data corresponding to IDSs of the Data Dictionary. While there are other tools and libraries to manipulate IDSs (e.g. IMASPy and OMAS, both for Python), the Access Layer is, as far as we know, the only solution that covers Fortran, C++, Python, Matlab and Java programming languages.
Release notes for the Access Layer, including links to relevant JIRA trackers, can be found [here](https://confluence.iter.org/display/IMP/Access+Layer)._

### Multi-repo

In order to better control the development and release cycle for the various parts of the Access Layer, its historical repository (referred to as the mono-repo) is now divided into several repositories (as usual, access to these can be requested via the [servicedesk](https://jira.iter.org/servicedesk/customer/portal/1/create/257)):

- one for shared assets ([al-common](https://git.iter.org/projects/IMAS/repos/al-common/browse)),
- one for the core functionalities and optional backends ([al-core](https://git.iter.org/projects/IMAS/repos/al-core/browse)),
- one for the optional plugins ([al-plugins](https://git.iter.org/projects/IMAS/repos/al-plugins/browse)),
- one for each of the high-level APIs ([al-fortran](https://git.iter.org/projects/IMAS/repos/al-fortran/browse), [al-cpp](https://git.iter.org/projects/IMAS/repos/al-cpp/browse), [al-python](https://git.iter.org/projects/IMAS/repos/al-python/browse), [al-java](https://git.iter.org/projects/IMAS/repos/al-java/browse), [al-matlab](https://git.iter.org/projects/IMAS/repos/al-matlab/browse), [al-hdc](https://git.iter.org/projects/IMAS/repos/al-hdc/browse)).

> **Note on renaming of al-lowlevel to al-core**: during this split of the mono-repo, we decided to take this opportunity to rename the `al-lowlevel` repository to `al-core`.
> As this renaming was introduced after the very first tags in splitted repositories, we advise you to not use tags prior to the ones listed below in the following paragraphs. 

> **Note on automatic fulling of `ids_properties/version_put`**: the `version_put` structure of the `ids_properties` allowed to track the Data Dictionary version, 
> the Access Layer version as well as the language with which the IDS was written to the storage. With the splitting of the Access Layer, we want to track the versions 
> of `al-core` and `al-<language>` repositories. To avoid forcing updates in all IDSs, we have decided to store the `al-core` version in `version_put/access_layer` 
> and the version of `al-language` as a suffix of the language stored in `version_put/access_layer_language`, e.g. `java-5.2.1`.


#### Installation and developer documentation

A new build based on `CMake` was introduced with the new repositories. It allows users to easily install the single high-level API of your choice (e.g. `al-fortran` or `al-python`) together with its required dependencies: the `data-dictionary`, the `al-core` and `al-common` (by default dependencies are obtained from the `main` branch). Detailed information about the configuration, build and install is available in the [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/dev/building_installing.html). More details for developers can be found in this [other page](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/dev/dev_guide.html).

Work is also ongoing towards the installation of the various components and APIs of the Access Layer with EasyBuild scripts (see this [pull-request](https://git.iter.org/projects/IMEX/repos/easybuild-easyconfigs/pull-requests/310/overview)): with this approach, several environment modules will be created for each component, and a meta-module (`IMAS`) will be added on top. For those who prefer to keep using the `installer` to build the library and install a single `IMAS` module, a dedicated [installer branch](https://git.iter.org/projects/IMAS/repos/installer/browse?at=refs%2Fheads%2Ffeature%2Fal-split) was made.


#### [al-common 1.0.3](https://git.iter.org/projects/IMAS/repos/al-common/browse?at=refs%2Ftags%2F1.0.2)
_The `al-common` repository contains shared documentation and CMake scripts that will support the build and install of the various components and interfaces of the Access Layer._

It contains the latest version of the shared documentation (not specific to a given language API) in `reStructuredText` format, CMake scripts to fetch and build dependent repositories and to properly find required third-party software (e.g. `MDSplus` and `SaxonHE`). It also introduces a minimal script `al_env.sh` that helps setting up your runtime environment (see [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/dev/building_installing.html#use-the-high-level-interface) for more information). 



#### [al-core 5.2.2](https://git.iter.org/projects/IMAS/repos/al-core/browse?at=refs%2Ftags%2F5.2.2)
_The al-core repository contains the core (formerly named "lowlevel") parts of the library, which do not depend on the Data Dictionary version, and includes the various backends for the access of data from a file-based, memory or network based storage. It is written in C++ and requires Boost._

This version introduces a preset to CMake for easily switching from `ssh` to `https` protocol when fetching repositories.
It also allows now to specify the default occurrence with an explicit `"/0"` suffix for relevant high-level APIs (e.g. in Fortran or Java APIs, the default 
`equilibrium` IDS can now be identified with either `equilibrium` or `"equilibrium/0"`). Finally it corrects the following issues:

- a file handler issue with the `HDF5 backend` that can result in segmentation faults with recent toolchains
- a bug in the implementation of `list_all_occurrences` in the ` HDF5 backend` 
- a couple of memory leaks in `Python bindings` 
- a couple of issues in handling mapping URIs in the `UDA backend` 


#### [al-fortran 5.2.1](https://git.iter.org/projects/IMAS/repos/al-fortran/browse?at=refs%2Ftags%2F5.2.1)
_The al-fortran repository contains the Fortran API of the Access Layer. It depends on the Data Dictionary._

This version has its CMake configuration relying on the renamed `al-core`. It also corrects the following issues:

- a couple of bugs in the code generation for tests that are affecting DD4 only (for the case of constant IDSs and the removal of `error_upper/lower` in `grid_ggd`)
- a couple of missing API functions in the documentation (`imas_close` and `al_build_uri_from_legacy_parameters`)


#### [al-cpp 5.2.1](https://git.iter.org/projects/IMAS/repos/al-cpp/browse?at=refs%2Ftags%2F5.2.1)
_The al-cpp repository contains the C++ API of the Access Layer. It depends on the Data Dictionary and requires Blitz++._

This version has its CMake configuration relying on the renamed `al-core`. It also improves the error messages returned by the `validate` function during 
coordinate checks.


#### [al-python 5.2.1](https://git.iter.org/projects/IMAS/repos/al-python/browse?at=refs%2Ftags%2F5.2.1)
_The al-python repository contains the Python API of the Access Layer. It depends on the Data Dictionary and requires Numpy._

This version has its CMake configuration relying on the renamed `al-core`. It also corrects the following issues:

- a bug in handling `UDA mapping` URIs (wrongly replacing `shot` in query arguments) 
- a bug in the implementation of the non-backward compatible change mechanism (NBC) that affects the `neutron_diagnostic` IDS with `DD == 3.41.0`
- a deprecation of `shot` as named argument in `DBEntry` (while `pulse` is being preferred, this deprecation was reverted to avoid breaking `iWrap` Python actors)
- a bug in the code generation of the API for the case of constant IDSs (only relevant for DD4)


#### [al-java 5.2.1](https://git.iter.org/projects/IMAS/repos/al-java/browse?at=refs%2Ftags%2F5.2.1)
_The al-java repository contains the Java API of the Access Layer. It depends on the Data Dictionary._

This version has its CMake configuration relying on the renamed `al-core`. It also improves the error messages returned by the `validate` function during 
coordinate checks and introduces the [`imasjava.utilities`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/java/5.2/api_utilities.html#package-imasjava.utilities) package to improve the allocation of arrays of structures (AoS). Finally it corrects the following issues:

- a possible resource leak while handling io streams
- a bug in example code consecutive to a fix in the return size for AoS by the MDSplus backend


#### [al-matlab 5.2.1](https://git.iter.org/projects/IMAS/repos/al-matlab/browse?at=refs%2Ftags%2F5.2.1)
_The al-matlab repository contains the Matlab API of the Access Layer. It depends on the Data Dictionary._

This version has its CMake configuration relying on the renamed `al-core`. It also improves the error messages returned by the `validate` function during 
coordinate checks. It also corrects the following issues:

- a bug in the implementation of the non-backward compatible change mechanism (NBC) that affects the `neutron_diagnostic` IDS with `DD == 3.41.0`
- a bug in the code generation of the tests for the case of constant IDSs (only relevant for DD4)
- a missing header when compiling the MEX interface with GCC13/icpx2024


#### [al-plugins 0.3.0](https://git.iter.org/projects/IMAS/repos/al-plugins/browse?at=refs%2Ftags%2F0.3.0)
_The al-plugins repository contains various C++ plugins that can be attached to the processing of various IDS nodes. This intermediate level between the core and the high-level language API is still experimental._

A few bug fixes in this experimental functionalities of the Access Layer. You can learn more and try by yourself by looking at this [part of the documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/dev/plugins.html#plugins-framework-for-the-imas-access-layer).


#### [al-hdc 0.0.2](https://git.iter.org/projects/IMAS/repos/al-hdc/browse?at=refs%2Ftags%2F0.0.2)
_The al-hdc repository contains the Hierachical Data Container (HDC) C++ API of the Access Layer. It has bindings for Fortran, Java, Python and Matlab. It does not depend on the Data Dictionary. This interface and the underlying HDC library is still experimental._

This is the first alpha release of the [HDC](https://github.com/ukaea/hdc) interface for the Access Layer. The documentation for [C++](https://git.iter.org/projects/IMAS/repos/al-hdc/browse/docs/cpp.md), [Fortran](https://git.iter.org/projects/IMAS/repos/al-hdc/browse/docs/fortran.md), [Java](https://git.iter.org/projects/IMAS/repos/al-hdc/browse/docs/java.md), [Matlab](https://git.iter.org/projects/IMAS/repos/al-hdc/browse/docs/matlab.md) and [Python](https://git.iter.org/projects/IMAS/repos/al-hdc/browse/docs/python.md) as well as a list of [known issues](https://git.iter.org/projects/IMAS/repos/al-hdc/browse/docs/known_issues.md) are directly available in the repository and should allow you to get started. 



### [Mono-repo](https://git.iter.org/projects/IMAS/repos/access-layer/browse)

#### [5.1.1](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F5.1.1)

This patch was released on 19 March 2024 and fixes the following:

- a compilation issue (conflicting typedef declaration) of the `HDF5 backend` with HDF5 >= 1.12
- an error when compiling the Non-Backward-Compatible change (NBC) mechanism in the `Python interface` for the `neutron_diagnostics` in DD 3.41.0

> **Note**: further developments on the Access Layer 5 branch will only happen in the split repositories from now on.


#### [4.11.10](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.10)

This bugfix version was released on 28 March 2024 and addresses the following issues:

- a memory leak in the `Python interface`
- an error when compiling the Non-Backward-Compatible change (NBC) mechanism in the `Python interface` for the `neutron_diagnostics` in DD 3.41.0
- a bug in the `MDSplus backend` where some empty arrays of structure (AoS) are reported with a wrong size
- the lack of support in the `Matlab interface` for versions 2020a, 2022b, 2023a, 2023b


#### [4.11.9](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.9)

This bugfix version was released on 30 January 2024 and addresses the following issues:

- a possible segmentation fault in the `HDF5 backend` when reading large string arrays
- a bug in the `HDF5 backend` when appending slices with newly allocated elements
- a potential resource leak in `Java interface`
- an error in the generated code of the `Fortran interface` identifier library with DD >= 3.41.0 (removal of _unique_ attribute)
- a Makefile issue in the `Python interface`


## IMASPy
_IMASPy is a pure-python library to handle arbitrarily nested data structures. It is designed for interacting with Interface Data Structures (IDSs) as defined by the Integrated Modelling & Analysis Suite (IMAS) Data Model._

### [1.0.0](https://git.iter.org/projects/IMAS/repos/imaspy/browse?at=refs%2Ftags%2F1.0.0)

This version was released on 19 January 2024 and was used during the 2-hour online advanced training (the training material is available as part of the documentation [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/courses/advanced_user_training.html#advanced-imaspy)). It brings the following new features:

- Supporting Access Layer 5.x: IMASPy can now work with Access Layer versions 4.11.x, 5.0.0 and 5.1.0
- Adding [`imaspy.util.calc_hash`](https://git.iter.org/projects/IMAS/repos/imaspy/browse/imaspy/util.py#161) to calculate a hash of the data stored in an IDS
- Updating command line interface. Use `imaspy --help` for more details
- Now `imaspy.DBEntry` can be used as Context Manager in a with-statement
- Adding several new Exception types in the [`imaspy.exception`](https://git.iter.org/projects/IMAS/repos/imaspy/browse/imaspy/exception.py) module, which can be used to catch specific errors
- Adding a new `autoconvert=False` keyword option to `DBEntry.get` and `DBEntry.get_slice` to obtain an IDS in exactly the same Data Dictionary version as it was stored in
- Improved dictionary-like access in IDSs and metadata: `core_profiles["profiles_1d[0]/grid/rho_tor_norm"]` is equivalent to `core_profiles.profiles_1d[0].grid.rho_tor_norm`
- Adding new method `DBEntry.list_all_occurrences` (requires AL >= 5.1) which lists all occurrences stored in the Data Entry for a given IDS name
- Improving the IDS conversion by adding support for successive renames in Data Dictionary metadata
- Support for new environment variables `IMAS_AL_SERIALIZER_DIR` and `IMASPY_LOGLEVEL` (more info [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/configuring.html#configuring-imaspy))



## GGD-VTK
_GGD-VTK is a plugin that aims at importing and visualizing in Paraview any meshes stored in the Generalized Grid Description structures of the IDSs._

### [0.3.0](https://git.iter.org/projects/IMEX/repos/ggd-vtk/browse?at=refs%2Ftags%2F0.3.0)

This version was released on 26 March 2024 and contains the following fixes and enhancements:

- The display of `mhd` and `radiation` IDSs has been improved: we can now explore most of the results from JOREK (special thanks to Javier Artola for his fixes and test data);
- Compatibility with both Access Layer 4 and 5;
- Units are now taken from the Data Dictionary.

![Example of visualization of poloidal flux surfaces from a JOREK disruption simulation.](mhd-ggd.png){width=85%}

You can use this version on SDCC by loading the environment module `GGD-VTK/0.3.0-foss-2020b` and then launching ParaView. Under the menu item `Sources` you will find `VTKGGDTools` with a list of the IDS with GGD structures that you can read. This SDCC environment module is conservative in terms of the dependent libraries it uses: ParaView 5.10, Access Layer 4.11. You can easily swap to Access Layer 5 using the `-f` option `module switch -f IMAS/3.40.1-5.1.0-foss-2020b`. It will be updated to the latest IMAS and Paraview (5.12) as the latter becomes available with the 2023b toolchain.


## iWrap
_iWrap is a Python tool that generates standardized IMAS actors around physics codes written in C++, Fortran or Python. Its light GUI facilitates the description of the physics codes requirements by the developers, and its modular design based on plugins allows various types of actors to be targeted._

### [0.9.x](https://git.iter.org/projects/IMEX/repos/iwrap/browse?at=refs%2Ftags%2F0.9.3)

This version 0.9 brings the basic tutorial material and adds tooltips into the GUI. The patches (0.9.3 was released on 12 April 2024) are addressing the following issues:

- missing sources when entering debug mode (a regression introduced in version `0.8.x`)
- wordwrap for strings in the actor YAML description that breaks some install of actors when using long paths



# Ongoing developments

## Update on Data Dictionary 4

The implementation of the last changes is in progress, you can check the updated status in this [table](https://confluence.iter.org/display/IMP/Data+Dictionary+changes+for+major+version+4). The implementation of a conversion tool based on IMASPy has started to help you migrate some of your DD3 data into DD4. A first release candidate for DD4 shall be available in May and we expect `4.0.0` to be released this summer.

## IDStools 2

The major re-organization of the IDStools package will soon enter in its release pull-request. As there are many tools/scripts in it there won't be too many reviewers, so do not hesitate to tell us if you want to join the finale review (besides some last technical checks, we also expect to discuss the naming consistency of command line tools and their options). As an appetizer the current documentation for this future version can be accessed [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/devdocs/index.html).


# SDCC news (ITER's Scientific Data and Computing Center)

## New OS environment and IT security policy

Three years after the move to CentOS8 and the 2020b toolchain (based on GCC 10.2 and Python 3.8), the SDCC cluster is being updated to
Red Hat Enterprise Linux 9 (RHEL9). At a glance, the main changes will be the following:

- The first default toolchain for which we are installing all scientific software is 2023b (GCC 13.2 and Python 3.11.6, Intel OneAPI compilers `ifx/icx` 2023.2)
- There are two additional login nodes: sdcc-login04 and sdcc-login05 (with new NoMachine server)
- We are moving from Tcl environment modules into Lua ones (the default with EasyBuild, and which enables the powerful `module spider` search)
- 160 new nodes are being added in two phases, resulting in a total of 7,540 additional cores

While the entire migration will be completed by phases until Q4 2024, the first login and batch nodes are already available for you to test.
We expect that some libraries and codes may require a few updates (e.g. with [missing headers](https://gcc.gnu.org/gcc-13/porting_to.html)),
so try to check the compilation of your codes as soon as possible.

> **IT security update**: due to the increasing number of threats, overall IT security policy is being updated. For users of the SDCC cluster it has the following implications:
>
> - the access to internet resources from batch nodes is now impossible (you will need to fetch all needed resources from a login node before submitting your job)
> - ssh port forwarding/tunneling is now disabled (use NX or hop from sdcc-login.iter.org onto one of the login nodes)
> - regular service windows will be scheduled every three months, updating NoMachine and exposed servers to the latest releases (it will be announced in the hpc-users mailing list)






# Events and opportunities

## IMAS IPA position

An ITER Project Associate (IPA) position advert was just published at [https://www.iter.org/jobs/](https://www.iter.org/jobs/ipa?id=624), for a software developer who will participate in the design and development of user interfaces (UI) for various plasma simulation codes in IMAS. Please forward this to potential candidates and relevant mailing lists, and don't hesitate to contact us at [imas-administration@iter.org](mailto:imas-administration@iter.org) if you have any questions. The deadline for applications is 25 May 2024.


## New regular meeting on experimental data mapping

As a follow-up of the [first UDA data-mapping workshop](https://indico.iter.org/event/81/), we just launched a new regular meeting to discuss advances and issues in experimental data mapping into IMAS IDS. This 1-hour meeting is currently scheduled on the 2nd Wednesday of each month at 14:00 CE(S)T (but keep an eye on the IMAS [calendar](https://confluence.iter.org/display/IMP/calendars) as some occurrences may be moved or cancelled; you can also contact [imas-administration@iter.org](mailto:imas-administration@iter.org) to receive an outlook invite for your agenda or to propose another time slot if this one is not convenient). The focus during these meetings is to present and discuss IMAS tools that can support the data mapping efforts, bring issues and share tips when mapping the data, as well as sharing progress and priorities that will contribute to the validation of IMAS applications.

> **Where?** You can join us on [imasusers](https://imasusers.slack.com) Slack in the channel `#data-mapping`, follow the meeting notes and resources in [Confluence](https://confluence.iter.org/display/IMP/Experimental+data+mapping+coordination+meeting) and join the monthly meetings in Teams (click [here to join](https://teams.microsoft.com/l/meetup-join/19%3ameeting_MmY2MzcxNzktZDg1Ny00ZmVhLWJlMWMtNTRkNWQ1MDI3OGFi%40thread.v2/0?context=%7b%22Tid%22%3a%2209e89d02-ee53-4258-b2ed-0590d72a6f21%22%2c%22Oid%22%3a%2275e42c8f-3a75-4e3d-890e-990082762a57%22%7d), or [join on the web](https://www.microsoft.com/microsoft-teams/join-a-meeting) with meeting ID `375 246 759 300` and passcode `oficMj`).



## Data Dictionary webinar: developer training (21 May 2024)

The next IMAS webinar/training will focus on the development of the Data Dictionary (DD). It will happen on 21 May 2024 from 14:00 to 15:30 CEST.
It will aim at guiding potential contributors towards implementing and submitting changes to existing IDSs, as well as designing new IDSs from scratch.
We would also like to use this opportunity to gather your ideas about how the DD development and release cycle can be improved and lower the barrier
from contributors as well as reviewers from the community.

> **Where?** Building 72 room 2046 if you happen to be at the ITER Organization, or in Microsoft Teams, [click here to join the meeting](https://teams.microsoft.com/l/meetup-join/19%3ameeting_NzE2MmQ5ODAtNTBiMC00ZGZlLWJhY2UtMmE1ZWM4OTk3NDNl%40thread.v2/0?context=%7b%22Tid%22%3a%2209e89d02-ee53-4258-b2ed-0590d72a6f21%22%2c%22Oid%22%3a%2275e42c8f-3a75-4e3d-890e-990082762a57%22%7d) or [join on the web](https://www.microsoft.com/microsoft-teams/join-a-meeting) with meeting ID: `344 932 093 433` and passcode `VjrzEh`.



## Past events

In case you've missed them, here is a quick summary and some resources from past events.

### IMASPy advanced training

An hybrid training on [IMASPy](https://git.iter.org/projects/IMAS/repos/imaspy/browse) occurred on 24 January 2024 and was given by M. Sebregts and D. v. Vugt from Ignition Computing. It focused on advanced features made available in the version [1.0.0](https://git.iter.org/projects/IMAS/repos/imaspy/browse?at=refs%2Ftags%2F1.0.0) such as working using multiple Data Dictionary versions, accessing their respective metadata and coordinates, computing hashes from IDS data, etc... Dedicated exercises are available as part of the documentation [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/courses/advanced_user_training.html#advanced-imaspy).

### iWrap basic training

An hybrid tutorial on [iWrap](https://git.iter.org/projects/IMEX/repos/iwrap/browse) was held on 25 January 2024 and presented by A. Filipczak from PSNC. It focused on basic Python actor generation and usage from Fortran and C++ physics codes and used the version [0.9.2](https://git.iter.org/projects/IMEX/repos/iwrap/browse?at=refs%2Ftags%2F0.9.2). The tutorial instructions and material is available [here](https://git.iter.org/projects/IMEX/repos/iwrap/browse/tutorials) and will soon be integrated together with the rest of iWrap's [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/index.html).



# Staying in touch

- Without an ITER account: You can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-1c25gg4d1-rpiKnfQjIVBTBrAn37x~yA))
- With an [ITER account](https://www.iter.org/accountcreation): You can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server. (Subject to being covered by a suitable IMAS Collaboration Agreement.)
- Please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) if you want to share contributions to IMAS with the rest of the community (user stories, published results, news and milestones on ongoing developments) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to the targeted release branch when ready.

The next newsletter is scheduled for August 2024.
