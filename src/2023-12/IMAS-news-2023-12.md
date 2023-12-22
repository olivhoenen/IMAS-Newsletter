---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #6
date: December 2023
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

This sixth IMAS newsletter comes in addition to information available in the [Confluence pages](https://imas.iter.org) as well as announcements on the [imasusers' Slack](https://imasusers.slack.com). You can find all previous newsletters [here](https://confluence.iter.org/display/IMP/IMAS+Newsletter). 

Over the past few months several important events have occurred: two webinars focused on the use of MUSCLE3 and IMASPy software, a first workshop/training on experimental data mapping with UDA and the annual Integrated Modelling Expert Group (IMEG) meeting. You can find more information and some material in the [past events](#past-events) section next to announcements of new events which are planned in the coming one to four months. Don't hesitate to get in touch with us at [imas-support@iter.org](mailto:imas-support@iter.org) if you want to announce an event related to IMAS, or want to provide a short report on recent events. Whilst we want to continue proposing more webinars, online training and communication events, we don't want to spam the mailbox of the 600+ addresses listed in IMAS mailing-list, so from now on we will list these events on the calendar at [imas.iter.org](https://confluence.iter.org/display/IMP/calendars). Don't hesitate to subscribe to it (e.g. exporting it to `ical` and importing it into your agenda management software) to not miss our regular communication meetings and other webinars.

![IMAS events calendar](imas-calendar-subscribe.png){width=70%}

And as this is the last newsletter of the year we send our best **season's greetings!**



# Latest IMAS software releases


## Data-Dictionary
_The Data-Dictionary is the representation in XML (+ a small Python module) of all Interface Data Structure (IDS) that compose the IMAS data model. It is the most important and least optional part of the IMAS infrastructure.
Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table for more information about the changes described below and to find links to the relevant JIRA trackers and Bitbucket Pull Requests._

### [3.40.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.40.0)

This version, released on 7 December 2023, introduces three new IDSs: 

- [`spi`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/spi.html) for Shattered Pellets Injectors
- [`pf_plasma`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/pf_plasma.html) to describe the axisymmetric currents flowing in the plasma (to be used in circuit equations) 
- [`ferritic`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/ferritic.html) for ferritic material (such as inserts, TBMs, NBI shielding, welds, rebar, etc...)

It also extends the following IDSs: 

- [`bolometer`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/bolometer.html) to allow storing the results of tomographic reconstructions
- [`core_profiles`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/core_profiles.html) with a new statistics structure and a generic covariance matrix
- [`core_sources`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/core_sources.html) with added `code` structure for each `source` (similar as `core_transport`)
- [`edge_profiles`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/edge_profiles.html) with a new statistics structure
- [`ec_launchers`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/ec_launchers.html) with a new `o_mode_fraction` structure to record dynamic mix of `x/o` polarization
- [`equilibrium`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/equilibrium.html) with added flux coordinate variations that were missing 
- [`summary`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/summary.html) with disruption decay time information
- [`transport_solver_numerics`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/transport_solver_numerics.html) with the addition of a `name` to facilitate the use of control parameters
- [`wall`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/wall.html) with new wall component identiers and types (the `closed` attribute has been removed) and new electromagnetic quantities described at the wall 

It modifies or reorganize the structures and quantities from following IDSs (this may require immediate action on codes that are using these structures):

- [`coils_non_axisymmetric`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/coils_non_axisymmetric.html) vastly redesigned 
- [`em_coupling`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/em_coupling.html) with renamings and addition of coupling matrices following-up the introduction of the new `pf_plasma` IDS
- [`focs`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/focs.html) modification and refinement (the Fiber Optic Current Sensor IDS introduced in the previous release 3.39.0)
- [`gyrokinetics_local`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/gyrokinetics_local.html) renaming of the `gyrokinetics` IDS together with some restructuring and improvements
- [`ic_antennas`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/ic_antennas.html) with added `coupling_resistance` and marking `reflection_coefficient` _obsolescent_
- [`pf_active`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/pf_active.html) with a reorganization of force arrays by adding new `force_limits` structure and marking `vertical_force` and `radial_force` _obsolescent_

> **Note**: Keeping modified fields and marking them as **obsolescent** is usually done only for **active** IDSs and not for ones in **alpha** status. Nevertheless this was exceptionnally done in this case for both `ic_antennas` and `pf_active` as we recognize that these two IDSs are widely used in production. As a consequence of our recent [survey on experimental data mapping](#survey-and-tools-for-experimental-data-mapping) into IDSs, we will soon propose to move several IDSs to active status.

- [`pulse_schedule`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/pulse_schedule.html) with a single time base per structure, as well as changes in the `ec` structure to reflect updates of the `ec_launcher` IDS
- [`real_time_data`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/imas-3.40.0/real_time_data.html) going through a wide redesign of the `topic` structure

Finally, it specifies the convention ([ISO 31-11](https://en.wikipedia.org/wiki/ISO_31-11)) to be followed in IMAS for the conversion between cylindrical `(R,phi,Z)` and Cartesian `(X,Y,Z)` coordinates, namely the origin and `Z` axis align and the `X` axis corresponds to `phi = 0`.


> **Compatibility warnings with 3.40.0**: 
>
> - Python package `data_dictionary.idsdef`, which was introduced with version 3.38.0 of the Data-Dictionary, is now renamed `data_dictionary.idsinfo`
> - This version introduce a linked-chain of non-backward compatible tags which required a patch to the Access-Layer's Matlab and Python APIs, i.e. you will need `AL4 >= 4.11.8` and `AL5 >= 5.1.0`




## Access-Layer
_The Access-Layer library offers a multi-language API to read, write and manipulate data corresponding to IDSs of the Data-Dictionary. While there are other tools and libraries to manipulate IDSs (e.g. IMASPy and OMAS, both for Python), the Access-Layer is, as far as we know, the only solution that covers Fortran, C++, Python, Matlab and Java programming languages.
Release notes for the Access-Layer, including links to relevant JIRA trackers, can be found [here](https://confluence.iter.org/display/IMP/Access+Layer)._

### [5.1.0](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F5.1.0)

This second release of the Access-Layer version 5 family was released on 20 December 2023. 
It introduces the following new features:

- `validate` functions that verify the consistency of coordinates for array quantities are now available in [Fortran](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/5.1/api_ids.html#f/_/ids_validate), [C++](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/cpp/5.1/api_ids.html#_CPPv4N5IdsNs3Ids8validateEv), [Python](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/python/5.1/api_ids.html#imas.ids_base.IDSBase.validate), [Matlab](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/matlab/5.1/api_ids.html#ids_validate) and [Java](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/java/5.1/api_ids.html#ids_type.validate()). Note, this function is now called automatically by default when an IDS is `put` into a data-entry although this behavior can be controlled with the [environment variable](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/python/5.1/conf.html#environment-variables-controlling-hli-behaviour) `IMAS_AL_DISABLE_VALIDATION` (to be used wisely and with ver ystable code)
- Add a new `list_all_occurrences` function in [Fortran](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/5.1/api_dbentry.html#f/_/list_all_occurrences), [C++](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/cpp/5.1/api_dbentry.html#_CPPv4N5IdsNs3IDS20list_all_occurrencesEiPKcPKcRNSt6vectorI6stringEERNSt6vectorIiEE), [Python](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/python/5.1/api_dbentry.html#imas.DBEntry.list_all_occurrences), [Matlab](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/matlab/5.1/api_dbentry.html#imas_list_all_occurrences) and [Java](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/java/5.1/api_dbentry.html#imasjava.imas.listAllOccurrences(int,%20String,%20String)) to get information on available occurrences
- Add a new `is_defined` function in [Fortran](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/5.1/api_ids.html#f/_/ids_is_defined), [C++](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/cpp/5.1/api_ids.html#_CPPv4N5IdsNs3Ids9isDefinedEv), [Python](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/python/5.1/api_ids.html#imas.ids_base.IDSBase.isDefined), [Matlab](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/matlab/5.1/api_ids.html#ids_isdefined) and [Java](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/java/5.1/api_ids.html#ids_type.isDefined()) to check if the IDS was received empty
- Add an [environment variable](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/5.1/conf.html#backend-specific-environment-variables) `IMAS_AL_SERIALIZER_TMP_DIR` to control the folder used by some serialization protocols 
- Add the version of Data-Dictionary into the URI query of the UDA backend (useful on servers doing data mapping)
- Add support ina kefiles for OSX.12.7 and Matlab 2023a/b
- Add documentation for the [plugins framework](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/5.1/plugins.html#plugins-framework-for-the-imas-access-layer) that was introduced in 5.0.0

It also fixes several issues: 

- Bugs in HDF5 backend when handling a large list of strings and with new elements allocated in dynamic AoS written by slices (e.g. x_points in equilibrium)
- Example programs with inconsistent coordinates (detected thanks to the `validate` checks) and snippets relying on obsolescent quantities
- Boost library flags now relies on standard variables

Finally, this version starts preparing for Data-Dictionary 4 with the handling of alternate coordinates and of constant IDSs. 

> **Note**: For early testers of DD4, a test module named `IMAS/dev4-2020b` is installed on SDCC. It brings the latest [`develop/4`](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Fheads%2Fdevelop%2F4) version for the Data-Dictionary (DD4) together with latest [`develop`](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Fheads%2Fdevelop) version of the Access-Layer (AL5).



### [4.11.8](https://git.iter.org/projects/IMAS/repos/access-layer/browse?at=refs%2Ftags%2F4.11.8)

This patch version was released on 20 December 2023. It fixes an issue in the Java API that prevented the use of the HDF5 backend, and a crash in the HDF5 backend when an IDS written slice by slice has array quantities that goes from non-allocated to newly-allocated. It also addresses chained non-backward compatible changes introduced in different versions. 

> **AL4 support**: As already announced, AL4 receives only bug fixes. While there is currently no schedule to stop its support in the near future, be aware that AL4 won't be compatible with Data-Dictionary 4, so we encourage you to migrate your code to use AL5 instead (this [cheat sheet](https://confluence.iter.org/display/IMP/AL5+cheat+sheet) can help). 


## IMASPy 

_IMASPy is a pure-python library to handle arbitrarily nested data structures. It is designed for interacting with Interface Data Structures (IDSs) as defined by the Integrated Modelling & Analysis Suite (IMAS) Data Model._

### [0.8.0](https://git.iter.org/projects/IMAS/repos/imaspy/browse?at=refs%2Ftags%2F0.8.0)

This version was released on 19 October 2023 and was used during the 2-hour online training for beginners (the training material is available as part of the documentation [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/courses/basic_user_training.html)). 

Besides the new training material, this version brings the following new features:

- Lazy loading: Only retrieves quantities from the Access Layer backend when they are accessed. Results in a big performance boost when only a fraction of IDS data is required for plotting/analysis/computation/etc.
- IMASPy leaf nodes can now (in most cases) be used as if they're the wrapped data. Before this release, data mostly had to be unwrapped with .value before usage. This is now usually no longer required. For example:
  - In IMASPy 0.7.1: `plt.plot(core_profiles.profiles_1d[0].grid.rho_tor_norm.value, core_profiles.profiles_1d[0].electrons.temperature.value)`
  - In IMASPy 0.8.0 we no longer need the `.value`: `plt.plot(core_profiles.profiles_1d[0].grid.rho_tor_norm, core_profiles.profiles_1d[0].electrons.temperature)`
- Add utility functions for exploring IDSs and IDS data in the [`imaspy.util`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/generated/imaspy.util.html) package
- Improved representation of IMASPy objects, for example:
  
  ```python
  >>> imaspy.IDSFactory().core_profiles().ids_properties
  <IDSStructure (IDS:core_profiles, ids_properties)>
  ```

- [DD4] Support alternative coordinates for coordinate retrieval and validation. For example, in the `core_profiles` IDS, `core_profiles/profiles_1d/grid/rho_tor_norm` is marked as the unique (primary) coordinate field for all 1D quantities. Instead of `rho_tor_norm`, users may use the equivalent alternative coordinate `core_profiles/profiles_1d/grid/rho_tor`, or `psi`, or `rho_pol_norm`, …
- [DD4] Support for constant IDSs (no time-dependent quantities)

This release also brings the following changes and fixes:

- Updated documentation theme to [sphinx-immaterial](https://jbms.github.io/sphinx-immaterial/)
- Removed `visit_children` function from IDS objects and moved it to a new `imaspy.util` module
- Improved performance of [`ids_convert`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/generated/imaspy.ids_convert.html) (conversion of IDS between DD versions)
- Improved performance of IDS creation (also improves get and get_slice performance)
- Implemented a benchmarking suite based on asv
- Properly validate that a numpy array has the correct number of dimensions on assignment
- Do not create a copy of the data when storing a numpy array in an IDS
- Only verify maxoccur of an array of structures when using the MDSplus backend 
- Fix to enable building MDS+ models in toolchain 2022b

For any questions, comments or feedback you may have, you can contact the IMASPy team on the IMAS slack in #imaspy, 
or via IMAS JIRA tickets with *Component/s = IMASPy*.



## UDA [2.7.4](https://github.com/ukaea/UDA/releases/tag/2.7.4)
_UDA (Universal Data Access) is a library to provide data over the network in a unified data object._

This version, released on 28 November 2023, was used during the UDA and UDA mapping training (all material from this event is available at [https://indico.iter.org/e/udamappings2023]). 

It fixes SSL enabled clients, introduce server sub-settings necessary to properly call plugins used when mapping local experimental data into IMAS, and corrects pkg-config files. Also note that the build of windows clients is now covered within the CI pipeline.

> **Install note**: Setting up a UDA 2.7 server for remote access of IDS data requires the addition of the new [`imas_plugin`](https://git.iter.org/projects/IMAS/repos/uda-plugins/browse/source/imas/help.md?at=refs%2Fheads%2Fdevelop).




## Installer [1.10.1](https://git.iter.org/projects/IMAS/repos/installer/browse?at=1.10.0)
_The IMAS Installer is a set of scripts and Makefiles that help installing in one go the two core-most software components of IMAS: the Data-Dictionary and the Access-Layer. It is highly configurable depending on your needs in terms of external I/O libraries and programming language support. Usage details can be found in the [README](https://git.iter.org/projects/IMAS/repos/installer/browse/Readme.md) and in this [page](https://confluence.iter.org/display/IMP/Installation+of+IMAS+Infrastructure)._

A patch was released on 20 December 2023, with a couple of updates and a new `site-config` for Mac OSX.12.7.1.




## Viz [2.8.0](https://git.iter.org/projects/VIS/repos/viz/browse?at=refs%2Ftags%2F2.8.0)
_Viz is a general-purpose visualization tool with a GUI that allows browsing and plotting IDS quantities._

This version was released on 18 December 2023. This release is now fully compatible with Access-Layer 5 (as use of the deprecated `imas.ids` API was replaced by the `imas.DBEntry` API). It also brings the following new features and fixes:

- Better handling of the available backends (MDSplus and HDF5) when using the legacy `user,database,pulse,run` interface
- New interface accepting data-entry URIs, available next to the legacy interface (and disabled when Viz is used with Access-Layer 4)
- Allow array quantities to be plotted against their own index as an alternative from their usual coordinates 
- Fix for time under a dynamic array of structure

More details can be found in Viz [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/VIZ-doc/index.html).

> **Note**: Due to recent major changes (e.g. replacement of `PyQt5` with `PySide6`, replacement of `imas.ids` API with ` imas.DBEntry`, ...), you may encounter some issues when migrating from an older version to a newer or the otherway around. In such cases, please remove your local `.imasviz/VizGeneratedCode` before restarting Viz.



# Ongoing developments

### New Sphinx-based documentation for the Data-Dictionary

The historical [html](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/CI/latest.html) documentation is currently being migrated to a more modern, colourfoul and feature-rich system based on Sphinx (a first demonstrator is available [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx_doc_demo/index.html)) and enhanced with an embedded _querying tool_ for advanced search presented previously (separate demo is available [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/search_tool/index.html)). Another feature being added in the new documentation is the list of changes between the current version and any previous versions of the Data-Dictionary. The aim here is to make it easier to migrate a code's interface, especially when updating at a slower pace and jumping several versions. Listed here are additions, removals and other changes.

![IDS difference between the current and a selected DD version (work-in-progress)](ids-diff-beta.png){width=65%}


### Monitoring and improvement of IMASPy's performance

Since the 0.8.0 release, the IMASPy team has worked on improving the performance of the tool thanks to 
a suite of benchmarks and systematic performance monitoring with [`asv`](https://asv.readthedocs.io/).
Some nice improvements have been obtained!

- Performance of creating and filling IDSs has improved 5x, where IMASPy is now
  about 40% faster than the Access Layer Python HLI.
  
  ![IMASPy performance for filling an IDS](imaspy-performance-1.png){width=50%}

- Performance of ``put`` and ``put_slice`` has improved for sparsely filled
  IDSs. IMASPy is up to 55% faster (depending on the chosen backend) than the
  Access Layer Python HLI. When using the MDSplus backend, IMASPy is about 45%
  faster.

  ![IMASPy performance for putting an IDS](imaspy-performance-2.png){width=50%}

- Performance of ``get`` and ``get_slice`` has also improved compared to IMASPy
  0.8.0, although IMASPy is slightly slower than the Access Layer Python HLI. However, 
  enabling [lazy loading](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/lazy_loading.html)
  results in a big performance gain.
  
  ![IMASPy performance for getting an IDS](imaspy-performance-3.png){width=50%}

These performance improvements are part of the upcoming `1.0.0` release of
IMASPy, which is planned for early January 2024. The `1.0.0` release is also
covered in the upcoming [training webinar](#imaspy-webinar-advanced-training-january-2024).





# SDCC news (ITER's Scientific Data and Computing Center)

## Upgrades and changes on the cluster

The following upgrades and news may be of interest if you are a user of the SDCC cluster:

- The amount of memory (RAM) on login nodes `sdcc-login01`, `02` and `03` was increased from 384 to 768 GB (by consequence the [reserved](https://confluence.iter.org/pages/viewpage.action?pageId=406330856) memory for the system was reduced from 20 to 15%)
- A new SLURM partition `CentOS8.2` was added, it aggregates both partitions `gen9_ib_centos8` and `gen10_ib` (c06+c07=245 nodes). This partition can be used if your code can run on both CPU architectures (Broadwell and Cascade Lake)
- There is also a new page for tips and troubleshooting maintained by the SDCC team [here](https://confluence.iter.org/pages/viewpage.action?pageId=428671033)


> **Reminder for SDCC users**
> 
> - **Fair use of login nodes:** While the increase of memory on login nodes improved a lot responsiveness and user experience on the cluster, you are greatly encouraged to use batch nodes for CPU intensive and memory greedy tasks such as running long and/or parallel programs, as well as compiling large codes in parallel. Job submission (including interactive shell sessions) details are given [here](https://confluence.iter.org/pages/viewpage.action?pageId=406330863). And for times when the queues are full on the cluster and you have a quick run, compilation or debugging to do, don't forget that there is also a short job partition: [`gen10_ib_debug`](https://confluence.iter.org/pages/viewpage.action?pageId=448867239);
> - **Disk usage:** Recently the SDCC team found several users with multi-terabytes of files in their home space. Please remember to  regularly remove unnecessary files (temporary, failed runs, deprecated, ...). If you intend to run large simulations that requires many GB or even TB of disk space, please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) or [sdcc-team@iter.org](mailto:sdcc-team@iter.org). Quotas on homes will be discussed and implemented.





# Events and opportunities

For online training with hands-on material, access to SDCC cluster is advised, please contact us in advance if you need an account there (not automatic if you have an ITER account).

## IMASPy webinar: Advanced training (24 January 2024)

After the success of the beginners' online training for IMASPy (around 40 participants for this 2-hours session), a new webinar with training material for advanced users has been organized. It will happen on 24 January 2024 from 14:00 to 15:30 CET. 

Topics that will be covered in this training include:

- Using Data Dictionary metadata exposed by IMASPy
- Working with multiple Data Dictionary verions and converting IDSs between them
- Creating an `xarray.DataArray` from an IMASPy IDS, including units and coordinates

> This 1.5-hour training will be held on **24 January 2024 at 14:00 CET**. Connection details: Microsoft Teams meeting, [click here to join the meeting](https://teams.microsoft.com/l/meetup-join/19%3ameeting_YTdkNDZiMjgtMmI2Ny00MTA5LTk5YzQtMjYzNmM5NmQ1Nzc3%40thread.v2/0?context=%7b%22Tid%22%3a%2209e89d02-ee53-4258-b2ed-0590d72a6f21%22%2c%22Oid%22%3a%2275e42c8f-3a75-4e3d-890e-990082762a57%22%7d) or [join on the web](https://www.microsoft.com/microsoft-teams/join-a-meeting) with meeting IDD: `344 721 079 835` and passcode `PxVJbS`. 


## iWrap webinar: Basic training (25 January 2024)

A first iWrap online training and webinar will be organized on 25 January 2024 from 14:00 to 15:30 CET. Throughout this training we will guide code developers with generating a Python actor for their code written in Fortran, C++ and Python (simple toy examples will be provided to allow hands-on practice but you can also bring your own). Importing and combining the actors created within a Python workflow will also be covered. This event will end with a short presentation on ongoing developments and planned new features in iWrap. 

> This 1.5-hour training will be held on **25 January 2024 at 14:00 CET**. Connection details: Microsoft Teams meeting, [click here to join the meeting](https://teams.microsoft.com/l/meetup-join/19%3ameeting_YjBjNjNhNzItZTZkNS00MzdmLTlkZjUtOTNkOWRjMDU0NmQ3%40thread.v2/0?context=%7b%22Tid%22%3a%2209e89d02-ee53-4258-b2ed-0590d72a6f21%22%2c%22Oid%22%3a%2275e42c8f-3a75-4e3d-890e-990082762a57%22%7d) or [join on the web](https://www.microsoft.com/microsoft-teams/join-a-meeting) with meeting IDD: `353 169 673 840` and passcode `qvsPLh`. 


## Past events

In case you've missed them, here is a quick summary and some resources from past events.

### First workshop on experimental data mapping with UDA 

Approximately 30 participants gathered from 20 to 22 November 2023 (half of them on-site) to follow the presentation and training on UDA tools (client usage, server installation and setup, UDA JSON mapping plugin) given by J. Hollocombe and A. Parker (UKAEA). All presentations, hands-on instructions and notes from the discussions and exchanges during these three days can be found on Indico: [https://indico.iter.org/e/udamappings2023](https://indico.iter.org/e/udamappings2023). To allow further support and discussions, a dedicated channel `#data-mapping` was created in [imasusers.slack.com](https://join.slack.com/t/imasusers/shared_invite/zt-1c25gg4d1-rpiKnfQjIVBTBrAn37x~yA).

### IMASPy basic training (20 October 2023)

Almost 40 participants joined this 2-hours webinar given by M. Sebregts and D. v. Vugt (Ignition Computing). It started with a brief presentation of IMASPy (0.8.0) and was followed by a series of small exercises that you can find [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/courses/basic_user_training.html) (it is an integral part of IMASPy's documentation).

### MUSCLE3 webinar (20 September 2023)

Close to 30 participants followed this 1-hour presentation on MUSCLE3 given by D. van Vugt (Ignition Computing). It covered both MUSCLE3 and the MMSF theory behind it, its integration into IMAS as the Persistent Actor Framework and how it can be used to develop new coupled simulations. A recording of this webinar is available [here](https://iterorganization-my.sharepoint.com/:v:/g/personal/olivier_hoenen_iter_org/EYecJVij51FGpypIqXYi1AoBTEvCsmH_ic8ajO1YjkvYug?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZyIsInJlZmVycmFsQXBwUGxhdGZvcm0iOiJXZWIiLCJyZWZlcnJhbE1vZGUiOiJ2aWV3In19&e=0Ujt0P).



# Staying in touch

- Without an ITER account: You can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-1c25gg4d1-rpiKnfQjIVBTBrAn37x~yA))
- With an [ITER account](https://www.iter.org/accountcreation): You can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server. (Subject to being covered by a suitable IMAS Collaboration Agreement.)
- Please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) if you want to share contributions to IMAS with the rest of the community (user stories, published results, news and milestones on ongoing developments) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to `develop` when ready.

The next newsletter is scheduled in April 2024.
