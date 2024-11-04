---
title: |
  ![IMAS](../common/IMAS-logo.png){width=6cm}  
  Newsletter #8
date: October 2024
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

This eighth IMAS newsletter comes in addition to information available in the [Confluence pages](https://imas.iter.org) as well as announcements on the [imasusers' Slack](https://imasusers.slack.com). You can find all previous newsletters [here](https://confluence.iter.org/display/IMP/IMAS+Newsletter).

This newsletter comes together with the first release of Data Dictionary v4, which has been worked on in parallel to v3 for 18 months. This development was received with some skepticism in some parts of the community due to it bringing non-backward compatible changes to the DD. While stability and backward compatibility are clearly some of the most important concerns, it is also fundamental to aim at a data model which is lighter and has non-ambiguous and clearer definitions: this is the main drive behind this major update. In addition, the developer team has been working on tools to allow converting v3 data into v4, which will address the vast majority of the IDS fields while providing information on the few cases for which data cannot be converted. We will continue to improve the tools and their documentation to provide as smooth as possible transition to DD v4, which could also be seen as an opportunity to detect and fix some issues with historical data (typically in the coordinates' consistency, which is checked by Access Layer 5.x versions).



# Latest IMAS software releases


## Data Dictionary
_The Data Dictionary is the representation in XML (+ a small Python module) of all Interface Data Structures (IDSs) that compose the IMAS data model. It is the most important and least optional part of the IMAS infrastructure. Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table for more information about the changes described below and to find links to the relevant JIRA trackers and Bitbucket Pull Requests._


### [4.0.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F4.0.0)

This first version 4 of the Data Dictionary was released in October. It builds upon 10 years of development for version 3 (the latest release 3.42.0 is described in the follow-up section), on top of which it brings changes of definition, type, or name in some quantities, as well as the removal of all obsolescent quantities. The full documentation can be found [here](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/index.html#/), and below are highlighted the main differences with the version 3:

#### Change of definitions or types

* The poloidal flux [`psi`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html#equilibrium-time_slice-profiles_1d-psi) becomes defined as: "Integral of magnetic field passing through a contour defined by the intersection of a flux surface passing through the point of interest and a Z=constant plane. If the integration surface is flat, the surface normal vector is in the increasing vertical coordinate direction, Z, namely upwards." In the Tokamak Coordinate Conventions [doi: 10.1016/j.cpc.2012.09.010] this definition coincides with the poloidal flux function of the COCOS=17
* Changed the data type of [`z_n`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/core_profiles.html#core_profiles-profiles_1d-ion-element-z_n) (nuclear charge) that is used in several IDSs and was of type float.  It is now of type integer
* Overall revision of the [`dataset_description`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/dataset_description.html) IDS to generalize the way IMAS data entries are identified
* Redefinition of boundaries in the [`equilibrium`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html) IDS:
   * Redefinition of boundary [`elongation`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html#equilibrium-time_slice-boundary-elongation) and [`triangularity`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html#equilibrium-time_slice-boundary-triangularity)
   * In the [`time_slice/boundary`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html#equilibrium-time_slice-boundary) structure: `x_point`, `strike_point` arrays and `active_limiter_point` are removed
   * The new structure allows storing a single boundary that corresponds either to the definition of "boundary\_v3" (`psi_norm < 1`) or to the definition of "boundary\_separatrix\_v3" (`psi_norm = 1`)
   * The `boundary_separatrix` and `boundary_secondary_separatrix` structures are removed
   * The topology of additional magnetic surfaces containing X or O points can be described in the new [`countour_tree`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html#equilibrium-time_slice-contour_tree) structure
* Changed the definition of [`circuit/connections`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/pf_active.html#pf_active-circuit-connections) in the [`pf_active`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/pf_active.html) IDS
* Turned the [GGD](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/ggd_guide/doc.html)'s [`space/coordinates_type`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/edge_profiles.html#edge_profiles-grid_ggd-space-identifier) vector into a proper identifier structure
* Changed countour descriptions (e.g. [`outline`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/wall.html#wall-description_2d-limiter-unit-outline)) to follow ISO 19125-1 norm: closed boundary curves (linear rings) must include the end point (otherwise, it means they are open). The equality of the start and end points is used to assert that the curve is closed
* Clarification of indexing and improvement of the IDSPATH syntax
* Introduction of the [alternatives for coordinates](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/coordinates.html#alternatives-for-a-coordinate) feature (e.g. in [`core_profiles`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/core_profiles.html#core_profiles-profiles_1d-grid-rho_tor_norm))
* Clarification of the [`rho_tor_norm`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html#equilibrium-time_slice-profiles_1d-rho_tor_norm) and of the poloidal angle [`theta`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html#equilibrium-time_slice-profiles_2d-theta) in equilibrium 
* Correction of sign of `inverse` [poloidal plane coordinates indentifier](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/identifier/poloidal_plane_coordinates_identifier.html#poloidal-plane-coordinates-identifier)

#### Change of names

* Changed suffixes `*_tor` into `*_phi` to denote the toroidal component of a vector in the `(R,phi,Z)` right-handed cylinder coordinate system (change included in 3.42.0)
* Renamed some quantities for consistency:
   * `summary` IDS : `global_quantities/li` &rarr; `li_3` and `li_mhd` &rarr; `li_3_mhd`, `local/magnetic_axis/b_field` &rarr; `b_field_tor`
   * `pulse_schedule` IDS: `flux_control/i_plasma` &rarr; [`ip`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/pulse_schedule.html#pulse_schedule-flux_control-ip), `loop_voltage` &rarr; [`v_loop`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/pulse_schedule.html#pulse_schedule-flux_control-v_loop), `beta_normal` &rarr; [`beta_tor_norm`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/pulse_schedule.html#pulse_schedule-flux_control-beta_tor_norm)
   * `equilibrium` IDS: `global_quantities/beta_normal` &rarr; [`beta_tor_norm`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html#equilibrium-time_slice-global_quantities-beta_tor_norm), `constraints/bpol_probe` &rarr; [`b_field_pol_probe`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html#equilibrium-time_slice-constraints-b_field_pol_probe)
* Changed to American spelling "–ize" instead of "-ise" (e.g. [`thermalization`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/distributions.html#distributions-distribution-global_quantities-thermalization), [`ionization_potential`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/core_profiles.html#core_profiles-profiles_1d-ion-state-ionization_potential), [`mse_polarization_angle`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/equilibrium.html#equilibrium-time_slice-constraints-mse_polarization_angle), ...)
* Renamed "toroidal flux loop" as "poloidal flux loop" in the [`magnetics_flux_loop_type_identifier`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/identifier/magnetics_flux_loop_type_identifier.html) (used in the `magnetics` IDS)
* In subsystems-related IDSs, change (`name`, `identifier`) to (`name`, `description`) with the same definition everywhere (e.g. in [`bolometer/channel`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/bolometer.html#bolometer-channel), [`magnetics/flux_loop`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/4.0/generated/ids/magnetics.html#magnetics-flux_loop), ...):
   * `name` : Short string identifier (unique for a given device)
   * `description` : Description, e.g. “channel viewing the upper divertor”
* Similarly, `label` of chemical elements is replaced by `name` (which was introduced in 3.42.0)

#### Removal of obsolescent fields:

* Removed all obsolescent nodes from DDv3, this includes the removal of all `*_error_index nodes`
* Deleted obsolete substructures in the `transport_solver_numerics` IDS
* `dataset_description`, `dataset_fair`, `amns_data`, `gyrokinetics_local` and `real_time_data` IDSs become constant IDSs (root `time` and `code/output_flag` nodes removed)
* Removed error bars from some GGD leaves: `space/objects_per_dimension/object/geometry`, `measure` and `geometry_2d`


> **Conversion note**: the tool that can tentatively convert data-entries from DD version 3 into version 4 is implemented in [`imaspy`](https://git.iter.org/projects/IMAS/repos/imaspy/browse) since its 1.1.0 release (described later in this newsletter). With your feedback and tests on more databases, we can expect that the [`convert`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/changelog.html#improved-conversion) function of imaspy will continue to improve in the coming weeks or months, so please try to always use the latest version available at the time. 



### [3.42.0](https://git.iter.org/projects/IMAS/repos/data-dictionary/browse?at=refs%2Ftags%2F3.42.0)

This version was released in August and is preparing the transition to version 4:

- it replaces all the `label` as `name` throughout the IDSs (`label` is now marked as obsolescent and will be removed in DD4)
- it replaces all the `_tor` suffixes as `_phi` to be in line with standard `r,phi,z` for cylinder coordinates (`_tor` suffixed fields are marked obsolescent and will be removed in DD4)
- it renames and changes the type of array of strings [`ids_properties/provenance/node(:)/sources(:)`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.41/generated/util/ids_properties.html#ids_properties-ids_properties-provenance-node-sources) into the array of structures [`ids_properties/provenance/node(:)/reference(:)`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/util/ids_properties.html#ids_properties-ids_properties-provenance-node-reference) (each `reference` can have a `name` and a `timestamp`)

> **Backward-compatibility note**: metadata is added to keep trace of the renamings above, and to allow data access libraries (`imaspy`, `al-python` and `al-matlab`) to convert the data stored in previous DD versions. However, the two changes below do require code updates.

- it marks as obsolescent the old explicit structures of `em_coupling`, as the flexible [`coupling_matrix`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/em_coupling.html#em_coupling-coupling_matrix) introduced in 3.39.0 shall be used instead
- it introduces in [`tf`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/tf.html#tf-coil) the same description of `conductor` which was introduced in `coils_non_axisymmetric` in DD 3.40.0


This version introduces 3 new IDSs still in prototyping phase: [`plasma_profiles`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/plasma_profiles.html), [`plasma_sources`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/plasma_sources.html) and [`plasma_transport`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/plasma_transport.html). The purpose of the early release of these IDSs is to allow testing them in-situ as potential replacements for the corresponding `core_*`, `edge_*` and `mhd_*`. Tests shall demonstrate that current core (resp. edge) codes can easily switch to the new IDSs without access overheads, as well as demonstrate that the new IDSs can describe consistently the plasma for core+edge simulations. 


Extensions of some IDSs:

- [`thomson_scattering`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/thomson_scattering.html) with more machine description information which will be used by synthetic diagnostics
- the `distributions` `GGD` is being extended to better describe the particles trajectories with the [`orbit`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/distributions.html#distributions-distribution-ggd-orbit), the [`orbit_frequency_pol`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/distributions.html#distributions-distribution-ggd-orbit_frequency_pol), the [`amplitude`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/distributions.html#distributions-distribution-ggd-amplitude) and the [`orbit_type`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/distributions.html#distributions-distribution-ggd-orbit_type)


Changes in some IDSs that may require an update of your codes:

- [`ece`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/ece.html) with a renaming of `t_e` into `t_radiation` plus the addition of calibration information 
- [`gyrokinetics_local`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/gyrokinetics_local.html) with various renamings and additions


Other small fixes:

- a definition in [`core_profiles`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/core_profiles.html#core_profiles-profiles_1d-rotation_frequency_tor_sonic)
- coordinates in [`amns`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/amns_data.html#amns_data-process-charge_state-table_1d)
- units in [`summary`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/summary.html#summary-pedestal_fits)
- ensure the same definition of `rho_tor` in [`core_profiles`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/core_profiles.html#core_profiles-profiles_1d-grid-rho_tor) and [`equilibrium`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/equilibrium.html#equilibrium-time_slice-profiles_1d-rho_tor)
- remove misleading `<coordinate_same_as>` in the GGD 






## Access Layer
_The Access Layer library offers a multi-language API to read, write and manipulate data corresponding to IDSs of the Data Dictionary. While there are other tools and libraries to manipulate IDSs (e.g. IMASPy and OMAS, both for Python), the Access Layer is, as far as we know, the only solution that covers Fortran, C++, Python, Matlab and Java programming languages.
Release notes for the Access Layer, including links to relevant JIRA trackers, can be found [here](https://confluence.iter.org/display/IMP/Access+Layer)._

### Reminders on the repository splitting (AL>=5.2)

Since version `5.2`, the Access Layer is no longer managed in a single monolithic repository. Its various components are now kept in separated repositories and can be individually [configured and installed with cmake](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/python/dev/building_installing.html). 

As a reminder, access to these can be requested via the [servicedesk](https://jira.iter.org/servicedesk/customer/portal/1/create/257)):

- [al-core](https://git.iter.org/projects/IMAS/repos/al-core/browse) for the core functionalities and optional backends,
- [al-plugins](https://git.iter.org/projects/IMAS/repos/al-plugins/browse) for the optional plugins (alpha),
- [al-fortran](https://git.iter.org/projects/IMAS/repos/al-fortran/browse), [al-cpp](https://git.iter.org/projects/IMAS/repos/al-cpp/browse), [al-python](https://git.iter.org/projects/IMAS/repos/al-python/browse), [al-java](https://git.iter.org/projects/IMAS/repos/al-java/browse) and [al-matlab](https://git.iter.org/projects/IMAS/repos/al-matlab/browse) for the Fortran, C++, Python, Java and Matlab APIs respectively.

> **Update**: with a future move to open platforms in mind, we have merged the shared assets from `al-common` into `al-core` in version `5.3`


### [al-core](https://git.iter.org/projects/IMAS/repos/al-core/browse?at=refs%2Ftags%2F5.3.1) 
_The al-core repository contains the core (formerly named "lowlevel") parts of the Access Layer library. It does not depend on the Data Dictionary and includes various backends for file-based, memory or network based storage. It is written in C++, requires Boost and contains shared documentation and CMake scripts that support the build and install of the various components and interfaces of the Access Layer._

| Description                                                                                                                                                                                           | Version |
|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------:|
| Fix a memory leak in string handling for HDF5 backend                                                                                                                                                 |   5.3.2 |
| Fix compatibility with UDA>=2.7.6 and with cython-cmake>=0.2.0                                                                                                                                        |   5.3.1 |
| Add new flexbuffers protocol for the [`serialize`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/5.3/api_ids.html#f/_/ids_serialize) function |   5.3.0 |
| Fix segfault in get_slice (memory backend)                                                                                                                                                            |         |
| Various fixes to enable pip install on Windows (documentation is being prepared)                                                                                                                      |   5.2.6 |
| Make `imas-core` (the Python binding package) pip-installable on Linux                                                                                                                                |   5.2.4 |
| Exceptions can be raised in Python bindings (use `imas._al_lowlevel.imas_core_config_enable_exceptions()` to enable this feature)                                                                     |         |
| Overload core functions to use std::string (used in al-cpp)                                                                                                                                           |         |
| Cython layer performance improvement                                                                                                                                                                  |         |
| Fix HDF5 backend bug with long paths and while closing datasets                                                                                                                                       |         |


### [al-fortran](https://git.iter.org/projects/IMAS/repos/al-fortran/browse?at=refs%2Ftags%2F5.3.0)
_The al-fortran repository contains the Fortran API of the Access Layer. It depends on the Data Dictionary._

| Description                                                                                                                                                                    | Version |
|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------:|
| Update CMake build after the merge of common assets into the core (**requires al-core>=5.3.0**)                                                                                |   5.3.0 |
| Add more examples in the [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/5.3/examples/examples_ToC.html) |         |
| Support for the `ifx` compiler                                                                                                                                                 |   5.2.2 |
| Improve the [`validate()`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/fortran/5.2/api_ids.html#f/_/ids_validate) routine    |         |


### [al-cpp](https://git.iter.org/projects/IMAS/repos/al-cpp/browse?at=refs%2Ftags%2F5.3.0)
_The al-cpp repository contains the C++ API of the Access Layer. It depends on the Data Dictionary and requires Blitz++._

| Description                                                                                                                                                                                                       | Version |
|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------:|
| Update CMake build after the merge of common assets into the core (**requires al-core>=5.3.0**)                                                                                                                   |   5.3.0 |
| Add more examples in the [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/cpp/5.3/examples/examples_ToC.html)                                        |         |
| Fix a bug in [`list_all_occurrences`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/cpp/5.3/load_store_ids.html#listing-all-occurrences-of-an-ids-from-a-backend) |         |


### [al-python](https://git.iter.org/projects/IMAS/repos/al-python/browse?at=refs%2Ftags%2F5.3.0)
_The al-python repository contains the Python API of the Access Layer. It depends on the Data Dictionary and requires Numpy._

| Description                                                                                                                                                                   | Version |
|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------:|
| Update CMake build after the merge of common assets into the core (**requires al-core>=5.3.0**)                                                                               |   5.3.0 |
| Add more examples in the [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/python/5.3/examples/examples_ToC.html) |         |
| Disable unittest for indirect coordinates in AMNS IDS (**removed from DD 3.42.0**)                                                                                            |         |
| Showcase `imas_core` exception enabling and handling in a [`DBEntry` example](https://git.iter.org/projects/IMAS/repos/al-python/browse/examples/test_dbentry.py#10-15)       |   5.2.2 |
| Move helper functions from `imas_core` to the Python interface (in `imasdef`)                                                                                                 |         |


### [al-java](https://git.iter.org/projects/IMAS/repos/al-java/browse?at=refs%2Ftags%2F5.3.0)
_The al-java repository contains the Java API of the Access Layer. It depends on the Data Dictionary._

| Description                                                                                                                                                                 | Version |
|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------:|
| Update CMake build after the merge of common assets into the core (**requires al-core>=5.3.0**)                                                                             |   5.3.0 |
| Add more examples in the [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/java/5.3/examples/examples_ToC.html) |         |
| Fix issue with serializer protocol encoding in the buffer                                                                                                                   |         |
| Remove un-necessary runtime dependency on some environment variables (`IMAS_PREFIX`, `AL_VERSION`, ...)                                                                     |   5.2.2 |
| Improve the [`validate()`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/java/5.2/api_ids.html#ids_type.validate()) method  |         |


### [al-matlab](https://git.iter.org/projects/IMAS/repos/al-matlab/browse?at=refs%2Ftags%2F5.3.0)
_The al-matlab repository contains the Matlab API of the Access Layer. It depends on the Data Dictionary._

| Description                                                                                                                                                                                    | Version |
|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------:|
| Add missing documentation for [`imas_build_uri_from_legacy_parameters`]() function                                                                                                             |   5.3.1 |
| Fix code to support CLang compiler on MacOSX                                                                                                                                                   |         |
| Update CMake build after the merge of common assets into the core (**requires al-core>=5.3.0**)                                                                                                |   5.3.0 |
| Add more examples in the [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/matlab/5.3/examples/examples_ToC.html)                  |         |
| Add missing [`imas_list_all_occurrences`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/ACCESS-LAYER-doc/matlab/5.3/api_dbentry.html#imas_list_all_occurrences) |   5.2.2 |
| Fix ASCII serializer protocol to support the use of several MATLAB instances in parallel                                                                                                       |         |




## IMASPy
_IMASPy is a pure-python library to handle arbitrarily nested data structures. It is designed for interacting with Interface Data Structures (IDSs) as defined by the Integrated Modelling & Analysis Suite (IMAS) Data Model._

### [1.1.0](https://git.iter.org/projects/IMAS/repos/imaspy/browse?at=refs%2Ftags%2F1.1.0)

This version was released in August and comes with numerous new functionalities:

- Add support for IMAS Access Layer Core >= 5.2 (which can be installed with `pip`)
- Add support for [`identifiers`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/identifiers.html#identifiers) defined by the Data Dictionary, allowing easy assignement:
```
csid = imaspy.identifiers.core_source_identifier
# We can set the identifier in three ways:
# 1. Assign an instance of the identifier enum:
core_sources.source[0].identifier = csid.total
# 2. Assign a string. This looks up the name in the identifier enum:
core_sources.source[0].identifier = "total"
# 3. Assign an integer. This looks up the index in the identifier enum:
core_sources.source[0].identifier = 1
```
- Add support for al-core 5.3 and the new and much faster [`FLEXBUFFERS_SERIALIZER_PROTOCOL`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/generated/imaspy.ids_defs.html#imaspy.ids_defs.FLEXBUFFERS_SERIALIZER_PROTOCOL)
- Add new helper functions in [`imaspy.util`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/generated/imaspy.util.html#module-imaspy.util), for instance [`idsdiff`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/generated/imaspy.util.idsdiff.html#imaspy.util.idsdiff) to compare two IDSs or sub-structures 
- Add an option [`ignore_unknown_dd_version`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/generated/imaspy.db_entry.DBEntry.html#imaspy.db_entry.DBEntry.get.ignore_unknown_dd_version) to allow tentative reading (with `get` or `get_slice`) of ancient IDSs (written with DD <= 3.21 or with AL < 4.2)

It also improves the IDS conversion between Data Dictionary versions to support type changes from 0D to 1D (including structure to array of structure, see this [supported conversions table](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/multi-dd.html#supported-conversions)) as well as multiple changes affecting the same field over several DD versions.

> **Note**: IMASPy 1.1.0 contains additional rules to allow the **conversion of Data Dictionary version 3.x to version 4.x**:
>
> - multiplying by a factor -1 some previously COCOS-dependent quantities (e.g. `psi`) 
> - modifying the `circuit(i)/connection` in `pf_active` 
> - update the `outline` for open/closed contours
> - change `space/coordinates_type` in GGD grid structures
>
> The conversion can be done directly via the command line: `imaspy convert --help`

Another new functionality was introduced to analyse the content of HDF5 data entries (it directly uses `h5py` to gather information about the H5 datasets, which takes just a few seconds). You can find [here more information](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/cli.html#imaspy-data-entry-analysis) about the tool and its two command lines `imaspy analyze-db` and `imaspy process-db-analysis`. Note that the `analyze-db` command expects a path to the data entry and not an IMAS URI, so you may need to combine it with a `find`, e.g. to analyze the entire ITER scenario database (takes a few minutes):
```
imaspy analyze-db `find /work/imas/shared/imasdb/ITER/3 -name "master.h5" -printf "%h "` 
```
After that, the `process-db-analysis` command allows to explore the results by summarizing the percentage of fields with data in each IDS (left) and by giving the details of the fields present in a given IDS (right):
![ITER_SCENARIOS_DB_ANALYSIS](iter-db-analysis.png){width=49%} ![EC_LAUNCHERS_ANALYSIS](ec-launchers-analysis.png){width=51%}

> **Call for community participation**: if you have HDF5 databases of IDS data, please try to analyze them with `imaspy analyze-db` and send us the generated compressed json file at [imas-support@iter.org](mailto:imas-support@iter.org) so we can try to build a global overview of the IDS usage in the community.

Finally, it introduces a new prototype functionality to allow storing IDS data in a portable binary self-described manner in a netCDF file (note that the [data format convention](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IMASPy-doc/netcdf/conventions.html) followed may change in a non-backward compatible manner in the next releases of the tool: this early alpha version is for testing purposes only). 




## IDStools [2.0.0](https://git.iter.org/projects/IMAS/repos/idstools/browse?at=refs%2Ftags%2F2.0.0)
_IDStools is a heterogeneous collection of Python scripts, modules and functions contributed by the community. Some tools are generic (e.g. apply to any IDS like `idscp`, `idsdiff`), others are use-case specific (e.g. focusing on a specific IDS or group of IDSs like `plotequilibrium` or `plotmachinedescription`). They may help users to explore and manipulate IMAS databases, data-entries and IDSs._

IDStools version 2.0 was finally released in August. It is a major restructuring of the package, with the following highlights:

- standard Python package design (legacy Fortran codes have been removed)
- documentation is now available through [Sphinx](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.0.0/index.html), as well as contributing [guidelines](https://git.iter.org/projects/IMAS/repos/idstools/browse/CONTRIBUTING.md)
- creation of Python modules in sub-packages [`compute`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.0.0/autoapi/idstools/compute/index.html), [`view`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.0.0/autoapi/idstools/view/index.html), [`domain`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.0.0/autoapi/idstools/domain/index.html) and [`utils`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.0.0/autoapi/idstools/utils/index.html), to improve reuse of functionalities
- most of the command line scripts have been renamed for consistency purpose, you can find the list of new scripts and their corresponding v1.x version in the [cheat sheet](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/idstools-doc/2.0.0/cheatsheet.html)
- improved logging and console output
- addition of CI tests

> **Note:** IDStools 2.x is **compatible with Access Layer >= 5 only**, to simplify the code base and the arguments of the command line scripts via the usage of IMAS URIs




## iWrap [1.0.0](https://git.iter.org/projects/IMEX/repos/iwrap/browse?at=refs%2Ftags%2F1.0.0)
_iWrap is a Python tool that generates standardized IMAS actors around physics codes written in C++, Fortran or Python. Its light GUI facilitates the description of the physics codes requirements by the developers, and its modular design based on plugins allows various types of actors to be targeted._

The version 1.0 of iWrap was released in October. It concludes 18 months of improvements and comprises several new features that are highlighted below: 

- Major reorganization of the actor's [description](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/documentation/project_description.html) in YAML: unify code's API for initialize, run and finalize (allows IDS and code params), change `openmp_flag` into a more generic `compiler_flags`
- Handling of additional [code parameters formats](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/documentation/developers_manual/07_code_parameters_handling.html): `json`, `namelist`, single string `xml`
- The actor methods are able to be run in separate processes (e.g. when called from DASK)
- Improving the local [configuration](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/documentation/installation_guide/iwrap_configuration.html) mechanism (does not rely on external `imas_config` anymore)
- Adding mechanism to verify [API compatibility](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/documentation/developers_manual/05_plugins_compatibility.html) between iWrap and its plugins
- Adding support for wrapping of [Java codes](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/documentation/code_standardization/code_standardization_java.html)
- Adding tutorial section in the documentation, for [beginners](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/tutorial/02_Basic/02_Basic_intro.html) and for more [experienced users](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/tutorial/03_Advanced/1_Introduction/01_Goals.html)
- Adding [developer documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IWRAP-doc/documentation/developers_manual.html)

The plugin that allows to generate MUSCLE3 actors was also released as version [`0.4.0`](https://git.iter.org/projects/IMEX/repos/iwrap-plugins-muscle3/browse?at=refs%2Ftags%2F0.4.0):

- Reflecting the latest changes in YAML description and the plugin API >= 2
- Allowing to generate skeleton code for MUSCLE3 actors (for manual wrapping)
- Improving the plugin installation mechanism


## MINT [1.2.0](https://git.iter.org/projects/VIS/repos/mint/browse?at=refs%2Ftags%2F1.2.0) and the iplot python modules

_ITER has developed a set of visualization modules to uniformize visualization and data exploration on-site. They are called "iplot modules" and they allow users to build their own bespoke visualization application and are independent of the graphical library being used. MINT is an example aplication that uses the "iplot modules". It allows to visualize both IMAS and CODAC data._

Version 1.2.0 of the MINT visualization tool has been released, together with its visualization python modules "iplot modules". This latest version adds many new features, both for IMAS and CODAC data, some of which are:

- support for RHEL9 and 8
- variable name browser; for IMAS, this lists the DD names for selection
- IMAS URI is fully supported, both as a global parameter and on a variable by variable basis
- import of custom python modules for signal operations

In the figure below you can see an example of several features of MINT and its modules. The data entry URI on the top left of the figure is used for the first plot on the right (stack 1). The second plot (stack 2, showing plasma current) uses its own URI, as defined in the "Pulse ID" column. The third plot (stack 3) shows electron temperature as a function of the normalized toroidal angle.

![](mint-imas.png){width=100%}


# SDCC news (ITER's Scientific Data and Computing Center)

## Migration to RHEL9 

The migration of SDCC and related services from CentOS8 to Red Hat Enterprise Linux 9 (RHEL9) continues:

- Only a single login node (sdcc-login01) and around 20 compute nodes currently remain on CentOS8
- 10 from the 15 linux agent in Bamboo continuous integration server ([ci.iter.org](https://ci.iter.org)) have already been migrated to RHEL9 so you are encouraged to migrate your build plans
- RHEL9 bamboo nodes are now placed under a new hypervisor allowing all agents to be compatible with AVX-512 instructions set (some issues were encountered without such support, especially in plans using certain Python libraries)

> **Known issues**: 
>
> - Due to the restricted use of SHA1 by RHEL9 (see this [article](https://www.redhat.com/en/blog/rhel-security-sha-1-package-signatures-distrusted-rhel-9)) it may happen that you are facing errors when trying to connect with `ssh` to an external server based on an old system (including while cloning a GIT repository). If you are facing such a situation and if the external server can't be updated please follow this [workaround](https://confluence.iter.org/x/89PhJg)
> - CI agents on RHEL9 may also face SSL related issues when fetching some resources from the internet which may require whitelisting the associated URLs (for that contact IT via [servicedesk](https://jira.iter.org/servicedesk/customer/portal/1))



# User story

## Installation of IMAS on a cluster at IPR and adaption of INDUCT code in IMAS

Amit K. Singh (IMEG Member IN-DA, from the Institute for Plasma Research/ITER-India) stayed at the ITER Organization during three weeks in September via the Visiting Researcher scheme. The aim of this visit was to integrate various codes developed at IPR/ITER-India into IMAS (such as INDUCT and OOPS). During this productive visit and with the support of the local expert team the following was achieved:

- The IMAS framework has been successfully installed and tested on the Indian HPC cluster "ANTYA" at IPR.
- The INDUCT code (INDUCTance calculation [^1]) has been successfully adapted within IMAS, and its simulation results have been validated against experimental data from flux loops. INDUCT is built on a filamentary model of both active and passive coils, and is primarily used to calculate eddy currents, as well as signals from flux loops and magnetic probes. The simulated data has been cross-validated with a range of SST-1 experimental discharges.
- Machine description for SST-1 was adapted to IDS, and a the cross-sectional view with the PF coils and Ohmic transformer sections is shown in the figure below on the left side (with 11 in-vessel and 12 out-vessel ﬂux loops shown with the cross mark symbols). 
- The next step in this effort involves the OOPS code (0D Optimization of Plasma Start-up [^2]), developed at IPR to analyse and optimize start-up experiments. OOPS has been benchmarked with codes such as DYON, SCENPLINT, and BKD0 for burn-through simulations for both the ITER and JET tokamaks. Following benchmarking, the code is used to analyze and optimize the plasma start-up scenario during the initial campaigns of the SST-1 tokamak. The OOPS code has its own advantages. The most important aspect of OOPS is that it is integrated with the INDUCT code which enables OOPS to self-consistently use simulated loop voltages for any given discharge. These loop voltages are estimated and validated with detailed experimental measurements from a suite of magnetic diagnostics in SST-1 as shown in the figure below on the right side (for a Vacuum shot #4364 - OH + BV).

![SST-1-MD](cross-sectional-SST-1.png){width=35%}           ![LOOP-VOLTAGE-COMPARE](loop_voltage_comparison.jpg){width=64%}

Finalizing the adaptation of OOPS in IMAS will require some extensions [^3] to the [`plasma_initiation`](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Data%20Model/sphinx/3.42/generated/ids/plasma_initiation.html) IDS, and then the entire INDUCT-OOPS coupling will be made available in IMAS.

[^1]: A. K. Singh et al, Fusion Eng. Des. 127, 216 594 (2018)
[^2]: [A. K. Singh et al, Phys. Plasmas 27, 042505 (2020)](https://pubs.aip.org/aip/pop/article/27/4/042505/318735/Parameter-space-validation-through-OOPS)
[^3]: [IMAS-5509](https://jira.iter.org/browse/IMAS-5509)



# Events and opportunities

## Regular meeting on experimental data mapping

An updated schedule was introduced for this recurrent meeting to discuss progress, issues and present new developments related to experimental data mapping into IMAS IDSs: the meeting is now alternating between a morning session at 9:00 CE(S)T on the second Wednesday of odd months and an afternoon session at 17:00 CE(S)T on the second Thursday of even months. Find notes, date of the next meeting and actions in our [Confluence page](https://confluence.iter.org/display/IMP/Experimental+data+mapping+coordination+meeting), and feel free to join the meetings on [Teams](https://teams.microsoft.com/l/meetup-join/19%3ameeting_MmY2MzcxNzktZDg1Ny00ZmVhLWJlMWMtNTRkNWQ1MDI3OGFi%40thread.v2/0?context=%7b%22Tid%22%3a%2209e89d02-ee53-4258-b2ed-0590d72a6f21%22%2c%22Oid%22%3a%2275e42c8f-3a75-4e3d-890e-990082762a57%22%7d) or get in touch through the `#data-mapping` channel on [imasusers](https://imasusers.slack.com).




## Past events

In case you've missed them, here is a quick summary and some resources from past events.

### Presentation and tutorial on `ids-validator`

A presentation of [IDS-Validator](https://git.iter.org/projects/IMEX/repos/ids-validator/browse) occurred on 7 October 2024 and was given by M. Sanders from Ignition Computing. It introduced this new tool, which is still in development phase, that aims at checking the validity of IDS data against a set of generic and case specific rules. It was followed by a set of simple exercises to get a first practical experience both as a user of the tool and for writing new rulesets. The exercises are available with the [documentation](https://sharepoint.iter.org/departments/POP/CM/IMDesign/Code%20Documentation/IDS-Validator/courses/basic_user_training.html) of the tool.


### IMEG meeting

The Integrated Modelling Expert Group gathered from 3 to 5 September at the ITER Organization. These three days gave the opportunity to the IMEG members to review the progress and plans of the Integrated Modelling programme for ITER as well as to present various domestic efforts which could contribute to it. Special focus was given to the plans for the validation of the plasma simulators, with lessons learned from the recent efforts to apply DINA-JINTRAC on MAST-U data mapped to IDSs, as well as to discuss the merits of introducing a Technical Readiness Level scale to ease and improve the coordinated development efforts for ITER applications. This meeting was also the occasion to thank Juhyung Kim (KFE) who chaired the IMEG during three years and to welcome Masayuki Yokohama (NIFS) into this role for the next term. 


# Staying in touch

- Without an ITER account: You can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-1c25gg4d1-rpiKnfQjIVBTBrAn37x~yA))
- With an [ITER account](https://www.iter.org/accountcreation): You can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server. (Subject to being covered by a suitable IMAS Collaboration Agreement or [IMAS Access Request](https://confluence.iter.org/display/IMP/IMAS+Access+Request).)
- Please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) if you want to share contributions to IMAS with the rest of the community (user stories, published results, news and milestones on ongoing developments) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to the targeted release branch when ready.


