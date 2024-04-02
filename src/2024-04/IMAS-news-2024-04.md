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
_The Data-Dictionary is the representation in XML (+ a small Python module) of all Interface Data Structure (IDS) that compose the IMAS data model. It is the most important and least optional part of the IMAS infrastructure.
Please refer to the [IDS discussion history](https://confluence.iter.org/display/IMP/IDS+discussion+history) table for more information about the changes described below and to find links to the relevant JIRA trackers and Bitbucket Pull Requests._

...



## Access-Layer
_The Access-Layer library offers a multi-language API to read, write and manipulate data corresponding to IDSs of the Data-Dictionary. While there are other tools and libraries to manipulate IDSs (e.g. IMASPy and OMAS, both for Python), the Access-Layer is, as far as we know, the only solution that covers Fortran, C++, Python, Matlab and Java programming languages.
Release notes for the Access-Layer, including links to relevant JIRA trackers, can be found [here](https://confluence.iter.org/display/IMP/Access+Layer)._

...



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






# SDCC news (ITER's Scientific Data and Computing Center)

## New environment

RHEL9, additional login nodes, lmod, toolchain, ...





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
