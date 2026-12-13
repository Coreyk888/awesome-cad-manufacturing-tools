# Awesome CAD Manufacturing Tools

A reference for exchanging CAD files, preparing drawings, inspecting geometry, and selecting tools for workshops and manufacturing. Entries link to project, vendor, or institutional sources. Tool capabilities and licenses are described by their respective publishers.

[![Validate resource catalog](https://github.com/Coreyk888/awesome-cad-manufacturing-tools/actions/workflows/catalog.yml/badge.svg?branch=main)](https://github.com/Coreyk888/awesome-cad-manufacturing-tools/actions/workflows/catalog.yml)
[![Check resource links](https://github.com/Coreyk888/awesome-cad-manufacturing-tools/actions/workflows/link-check.yml/badge.svg?branch=main)](https://github.com/Coreyk888/awesome-cad-manufacturing-tools/actions/workflows/link-check.yml)

[Compare the 52 resources](docs/resource-metadata.md) · [Download the TSV](resources.tsv) · [Changes](CHANGELOG.md)

**Maintainer disclosure.** OnlineCADTools maintains this catalog and publishes the OnlineCADTools STEP Viewer listed below. Independent resources retain their original positions and verification criteria.

<!-- BEGIN CATALOG -->

## Contents

- [CAD viewers and interchange](#cad-viewers-and-interchange)
- [STEP and solid modeling](#step-and-solid-modeling)
- [DXF tools and 2D drawing](#dxf-tools-and-2d-drawing)
- [STL, meshes and geometry validation](#stl-meshes-and-geometry-validation)
- [Laser cutting and sheet fabrication](#laser-cutting-and-sheet-fabrication)
- [CNC and CAM](#cnc-and-cam)
- [Browser-based CAD and geometry libraries](#browser-based-cad-and-geometry-libraries)
- [Jw_cad and Japanese drawing workflows](#jw_cad-and-japanese-drawing-workflows)
- [Technical references and learning](#technical-references-and-learning)

## CAD viewers and interchange

- [Autodesk Viewer](https://viewer.autodesk.com/) — Browser-based viewing and review of supported design files.
- [STP Viewer](https://www.stpviewer.com/) — Desktop viewer for STEP/STP files on Windows.
- [OCCT CAD Assistant](https://www.opencascade.com/products/cad-assistant/) — CAD and mesh viewer with file exchange tools.
- [OnlineCADTools STEP Viewer](https://onlinecadtools.com/en/tools/step-viewer) — Browser-local STEP inspection for individual files.
- [OpenCascade DRAW Test Harness](https://dev.opencascade.org/doc/overview/html/occt_user_guides__test_harness.html) — OCCT's interactive command interpreter for creating, loading and examining models.
- [CAD Exchanger](https://cadexchanger.com/) — CAD visualization and interchange tools for engineering file formats.

## STEP and solid modeling

- [FreeCAD](https://github.com/FreeCAD/FreeCAD) — Parametric modeler with STEP exchange and engineering workbenches.
- [CadQuery](https://github.com/CadQuery/cadquery) — Python library for building parametric solid models with STEP export.
- [build123d](https://build123d.readthedocs.io/) — Python toolkit for creating and composing boundary-representation models.
- [SolveSpace](https://solvespace.com/) — Constraint-based 2D and 3D modeler with export tools.
- [OpenSCAD](https://openscad.org/) — Script-driven solid modeling for reproducible geometry.
- [NIST STEP File Analyzer and Viewer](https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer) — Inspects STEP entities and reports product manufacturing information.

## DXF tools and 2D drawing

- [LibreCAD](https://librecad.org/) — 2D CAD editor that uses DXF in its drawing workflow.
- [QCAD](https://www.qcad.org/en/) — 2D drafting application with DXF drawing support.
- [ezdxf](https://ezdxf.readthedocs.io/) — Python library for creating, reading, auditing and transforming DXF files.
- [GDAL DXF driver](https://gdal.org/en/stable/drivers/vector/dxf.html) — GDAL vector driver and documentation for CAD-to-GIS DXF workflows.
- [Autodesk DXF Reference](https://help.autodesk.com/cloudhelp/2024/ENU/AutoCAD-DXF/files/GUID-A35B8C2A-1885-4A8E-8533-E61D8A423D62.htm) — Autodesk reference for DXF sections, entities and group codes.
- [Structural CAD Analyzer](https://serhanapak.github.io/pafta_araci/) — Traces column, beam, wall and grid candidates in structural DXF plans back to their source geometry.

## STL, meshes and geometry validation

- [MeshLab](https://www.meshlab.net/) — Desktop application for processing, cleaning and inspecting triangle meshes.
- [Blender 3D Print Toolbox](https://extensions.blender.org/add-ons/print3d-toolbox/) — Blender extension for inspecting mesh issues relevant to 3D printing.
- [trimesh](https://trimesh.org/) — Python tools for loading meshes and assessing properties such as watertightness.
- [Open3D](https://github.com/isl-org/Open3D) — Library for processing 3D data including point clouds and triangle meshes.
- [ADMesh](https://github.com/admesh/admesh) — Tools for reading and analyzing STL meshes and fixing selected connectivity problems.
- [Manifold](https://github.com/elalish/manifold) — Manifold triangle-mesh library with solid Boolean operations.

## Laser cutting and sheet fabrication

- [LightBurn Documentation](https://docs.lightburnsoftware.com/) — Vendor documentation for preparing and sending laser jobs.
- [VisiCut](https://github.com/t-oster/VisiCut) — Application and supported-device drivers for preparing laser cutter jobs.
- [Meerk40t](https://github.com/meerk40t/meerk40t) — Laser control and job preparation software for supported controllers.
- [Boxes.py](https://github.com/florianfesti/boxes) — Parametric generators for laser-cut boxes, joints and related shapes.
- [FreeCAD SheetMetal Workbench](https://github.com/shaise/FreeCAD_SheetMetal) — FreeCAD workbench for designing and unfolding sheet-metal parts.
- [Deepnest](https://github.com/Jack000/Deepnest) — Desktop nesting project for arranging 2D parts on sheet stock.
- [SVGNest](https://github.com/Jack000/SVGnest) — Browser-based nesting implementation for SVG shapes.

## CNC and CAM

- [LinuxCNC](https://linuxcnc.org/) — Machine-control software and documentation for CNC systems.
- [GRBL](https://github.com/grbl/grbl) — G-code motion controller firmware for supported AVR hardware.
- [FluidNC](https://github.com/bdring/FluidNC) — ESP32 CNC controller firmware with machine configuration and a web interface.
- [bCNC](https://github.com/vlachoudis/bCNC) — G-code sender and editor with CNC workflow utilities.
- [CAMotics](https://github.com/CauldronDevelopmentLLC/CAMotics) — Simulation and visualization of supported three-axis CNC toolpaths.
- [OpenCAMLib](https://github.com/aewallin/opencamlib) — Computational library for calculating CNC milling toolpaths.

## Browser-based CAD and geometry libraries

- [OpenCascade.js](https://github.com/donalffons/opencascade.js) — WebAssembly bindings for using OCCT from JavaScript.
- [replicad](https://replicad.xyz/) — JavaScript modeling library and browser workbench based on OCCT.
- [JSCAD](https://openjscad.xyz/) — JavaScript-based parametric modeling with browser and programmatic workflows.
- [CADmium](https://github.com/CADmium-Co/CADmium) — Browser CAD development project built with Rust and WebAssembly.
- [Open CASCADE Technology](https://github.com/Open-Cascade-SAS/OCCT) — CAD kernel for solid and surface modeling, visualization and data exchange.
- [Three.js](https://threejs.org/) — General-purpose 3D rendering library for browser applications.
- [dxf-viewer](https://github.com/vagran/dxf-viewer) — JavaScript viewer for integrating DXF display into web applications.
- [occt-import-js](https://github.com/kovacsv/occt-import-js) — JavaScript interface for importing formats supported by its OCCT bridge.

## Jw_cad and Japanese drawing workflows

- [Jw_cad](https://www.jwcad.net/) — Official Japanese page for the Windows 2D drafting application and downloads.
- [ezjww](https://github.com/monozukuri-ai/ezjww) — Rust library with Python and WebAssembly bindings for reading and converting Jw_cad drawings.
- [acorn-tools JWW Viewer](https://jww.acorn-tools.com/) — Browser viewer for Jw_cad drawings with separately described paid features.

## Technical references and learning

- [CAx Implementor Forum](https://www.mbx-if.org/home/cax/) — Interoperability community publishing STEP implementation resources.
- [Library of Congress Format Descriptions](https://www.loc.gov/preservation/digital/formats/fdd/descriptions.shtml) — Technical descriptions and preservation context for digital formats.
- [Harvard GSD FabLab file preparation](https://fablab.gsd.harvard.edu/places/laser-cutter/laser-tutorial/laser-file-preparation/) — Teaching lab workflow for laser geometry, layer conventions and duplicate lines.
- [University of Illinois Chicago CAD and Filetypes](https://makerspace.uic.edu/cad-filetypes/) — Makerspace guide to workshop file types and preparing files for laser or waterjet cutting.
- [Open Source Ecology](https://www.opensourceecology.org/) — Open hardware and manufacturing education project with machine designs and documentation.

<!-- END CATALOG -->

## Maintainer disclosure

The maintainers operate OnlineCADTools, which has one entry. See the [selection and review criteria](docs/editorial-policy.md), [contribution guide](CONTRIBUTING.md), and [license](LICENSE).
