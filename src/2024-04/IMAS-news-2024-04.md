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

... 



# Latest IMAS software releases


## Data-Dictionary
_The Data-Dictionary is the representation in XML (+ a small Python module) of all Interface Data Structure (IDS) that compose the IMAS data model. It is the most important and least optional part of the IMAS infrastructure. Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table for more information about the changes described below and to find links to the relevant JIRA trackers and Bitbucket Pull Requests._

...



## Access-Layer
_The Access-Layer library offers a multi-language API to read, write and manipulate data corresponding to IDSs of the Data-Dictionary. While there are other tools and libraries to manipulate IDSs (e.g. IMASPy and OMAS, both for Python), the Access-Layer is, as far as we know, the only solution that covers Fortran, C++, Python, Matlab and Java programming languages.
Release notes for the Access-Layer, including links to relevant JIRA trackers, can be found [here](https://confluence.iter.org/display/IMP/Access+Layer)._

> **IMPORTANT**: the Access-Layer is now splitted into several new repositories (as usual access to these can be requested via the [servicedesk](https://jira.iter.org/servicedesk/customer/portal/1/create/257)):
> 
> - one for each high-level API (al-fortran, al-cpp, al-python, al-java, al-matlab, al-hdc),  
> - one for the low-level and backends (al-lowlevel),
> - one for shared assets (al-common),
> - one for the plugins (al-plugins).





## IMASPy 
_IMASPy is a pure-python library to handle arbitrarily nested data structures. It is designed for interacting with Interface Data Structures (IDSs) as defined by the Integrated Modelling & Analysis Suite (IMAS) Data Model._

...




## GGD-VTK 
_GGD-VTK is a plugin that aims at importing and visualizing in Paraview any meshes stored in the Generalized Grid Description structures of the IDSs._

We have released version 0.3.0 with several fixes and enhancements. Here are some highlights:

* Display of `mhd` and `radiation` IDS has been improved: we can now explore most of the results from JOREK (special thanks to Javier Artola for his fixes and tests);
* Compatible with both Access Layer 4 and 5;
* Units are now taken from the Data Dictionary.

![Example of visualization of poloidal flux surfaces from a JOREK disruption simulation (pulse: `200000/1`, user: `artolaj`, DB: `JOREK_disruptions`).](mhd-ggd.png){width=85%}

You can use this version on SDCC by loading the environment module `GGD-VTK/0.3.0-foss-2020b` and then lauching ParaView. Under the menu item `Sources` you will find `VTKGGDTools` with a list of the IDS with GGD structures that you can read. 

This SDCC environment module is conservative in terms of the dependent libraries it uses: ParaView 5.10, Access Layer 4.11. You can easily swap to Access Layer 5 using the `-f` switch:

```> module swap -f IMAS/3.40.1-5.1.0-foss-2020b```

It will be updated to the lastest IMAS and Paraview (5.11.1) as the latter becomes available with the latest toolchain. 

...


## IDStools
_IDStools is a heterogeneous collection of Python scripts, modules and functions contributed by the community. Some tools are generic and acting at a database or IDS level (e.g. `db*` resp. `ids*`), and some tools are specific to a given IDS (e.g. `view*`). They may help users to explore and manipulate IMAS databases, data-entries and IDSs._



## H&CD Workflow



# Ongoing developments

## Update on Data-Dictionary 4

... delayed to take into account more breaking changes + updated schedule + table




# SDCC news (ITER's Scientific Data and Computing Center)

## New OS environment and IT security policy

Three years after the move to CentOS8 and the 2020b toolchain (based on GCC 10.2 and Python 3.8), the SDCC cluster is being updated to 
Red Hat Enterprise Linux 9 (RHEL9). At a glance, the main changes will be the following:

- The OS is based on GCC 11
- The first default toolchain for which we are installing all scientific software is 2023b (GCC 13.2 and Python 3.11.6, Intel OneAPI compilers `ifx/icx` 2023.2)
- There are two additional loging nodes: sdcc-login04 and sdcc-login05 (with new NoMachine server)
- We are moving from Tcl modules into Lua ones (the default with EasyBuild, and which enables the powerful `module spider` search) 
- Due to IT security enhancemenets, access to internet resources from batch nodes is not possible anymore, you will need to fetch all needed resources from a login node before submitting your job
- Regular service window will be scheduled every three months, updating NoMachine and exposed servers to the latest releases
- 160 new nodes are being added in two phases, resulting in a total of 7,540 additional cores

First login and batch nodes are available already for you to test. We expect that some libraries and codes may require a few updates 
(e.g. with [missing headers](https://gcc.gnu.org/gcc-13/porting_to.html)), so try to check the compilation of your codes as soon as possible. 

The tentative roll-out plan for migrating all CentOS8 nodes to RHEL9 is the following:

- April:
   - Additions: Two new SDCC login nodes on RedHat 9 + 76 Gen11 nodes.
   - New Nodes: 4 Gen9/10 nodes will be migrated to RedHat 9.
   - Login Options: Choose between three existing CentOS nodes (to reach the legacy cluster) or two new RedHat 9 nodes (to reach the New RedHat cluster).
- June:
   - Additions: 80 new Gen11+ nodes on RedHat 9.
   - OS Migration: One CentOS login node will be upgraded to RedHat 9.
   - Node Distribution: Approximately 120 nodes on CentOS and 280 nodes on RedHat 9.
   - CI Bamboo agents: 7 will be upgraded to RedHat 9.
- August:
   - Upgrade: All remaining nodes, CI bamboo agents, except for four Gen9/10 nodes and one login node.
- November:
   - Final Upgrades: All remaining nodes will be transitioned to RedHat 9.





# Events and opportunities


## Past events

In case you've missed them, here is a quick summary and some resources from past events.

### IMASPy advanced training (24 January 2024)

...


### iWrap basic training (25 January 2024)

...



# Staying in touch

- Without an ITER account: You can interact with the IMAS user community on Slack [imasusers](https://imasusers.slack.com) (request access [here](https://join.slack.com/t/imasusers/shared_invite/zt-1c25gg4d1-rpiKnfQjIVBTBrAn37x~yA))
- With an [ITER account](https://www.iter.org/accountcreation): You can follow and raise issues on JIRA: [https://jira.iter.org/projects/IMAS](https://jira.iter.org/projects/IMAS), and read documentation, tutorials and news on Confluence [https://imas.iter.org](https://imas.iter.org). You can also have access to the IO's [Git](https://git.iter.org) repositories and [CI](https://ci.iter.org) server. (Subject to being covered by a suitable IMAS Collaboration Agreement.)
- Please contact us at [imas-support@iter.org](mailto:imas-support@iter.org) if you want to share contributions to IMAS with the rest of the community (user stories, published results, news and milestones on ongoing developments) or directly clone the [imas-newsletter](https://git.iter.org/projects/IMEX/repos/imas-newsletter) Git repository, make a branch, push your edits and create a pull-request to `develop` when ready.

The next newsletter is scheduled in August 2024.
