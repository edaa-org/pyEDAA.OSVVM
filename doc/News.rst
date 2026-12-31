.. _NEWS:

News
####

See :gh:`pyEDAA.OSVVM Release Pages <edaa-org/pyEDAA.OSVVM/releases>` for detail release notes on every release.


.. _NEWS/2027:

2027
****


.. _NEWS/v0.10.0:

Version 0.10.0
==============

.. topic:: :gh:`v0.10.0 - unreleased <edaa-org/pyEDAA.OSVVM/releases/v0.10.0>`

   .. rubric:: Documentation

   * This page is new: it lists the news of each release. It replaces the section *News* on the landing page.


.. _NEWS/2026:

2026
****


.. _NEWS/v0.9.0:

Version 0.9.0
=============

.. topic:: :gh:`v0.9.0 - 31.12.2026 <edaa-org/pyEDAA.OSVVM/releases/v0.9.0>`

   .. rubric:: New Features

   * Python 3.15 is supported.
   * :program:`pyedaa-osvvm` accepts the options ``--quiet`` (``-q``), ``--verbose`` (``-v``) and ``--debug`` (``-d``).

   .. rubric:: Breaking Changes

   * ⚠️ pyTooling 10.11, pyVHDLModel 0.48 and pyEDAA.Reports 1.1 are required. pyTooling 8 and 9 are no longer
     supported. Update these packages together with pyEDAA.OSVVM, and read the breaking changes of
     :gh:`pyEDAA.Reports 1.0 <edaa-org/pyEDAA.Reports/releases/v1.0.0>`, too.
   * ⚠️ The Sphinx extension :mod:`pyEDAA.OSVVM.Sphinx` needs the new extra ``sphinx``. It uses pyTooling.Sphinx instead
     of sphinx_reports, and pyTooling.Sphinx isn't installed by default. Install ``pyEDAA.OSVVM[sphinx]`` to use the
     extension.
   * ⚠️ :mod:`pyEDAA.OSVVM.Build`: the constructors of ``Testcase``, ``Testsuite`` and ``TestsuiteSummary`` have the new
     parameters ``title``, ``summary`` and ``description`` after ``name``, and ``parent`` is a keyword-only parameter.
     Pass all parameters after ``name`` as keyword arguments, e.g. ``startTime=...`` and ``parent=...``.
   * ⚠️ :mod:`pyEDAA.OSVVM.CLI`: the class ``ProgramBase`` is removed. Derive from ``Application`` or from pyTooling's
     ``TerminalApplication`` instead.
   * ⚠️ :mod:`pyEDAA.OSVVM.CLI`: ``Application.programTitle`` is renamed to ``Application.HEADLINE``. Rename the
     attribute at every use; there is no alias.
   * ⚠️ :mod:`pyEDAA.OSVVM.CLI`: ``Application.ISSUE_TRACKER_URL`` is removed. Read
     ``pyEDAA.OSVVM.__issue_tracker_url__`` instead.

   .. rubric:: Changes

   * ``UnittestException`` in :mod:`pyEDAA.OSVVM.Build` derives from ``UnittestError``, the new name of
     pyEDAA.Reports' ``UnittestException``.
   * :program:`pyedaa-osvvm` ``version`` also prints the authors, the email address, the URLs of the project, its
     documentation and its issue tracker, and whether a newer version is available.
   * :program:`pyedaa-osvvm` exits with code 2, if the command line is wrong. Command ``project`` without an input
     prints an error message and its help page; before, it exited with code 1 and without a message.

   .. rubric:: Bug Fixes

   * :mod:`pyEDAA.OSVVM.Project` can be imported again after a new installation. v0.8.1 requires pyVHDLModel 0.37, which
     fails with pyTooling 8.18 and later: *Property 'Library' is read-only, so it can't have a setter.*

   .. rubric:: Documentation

   * The documentation is built with pyTooling.Sphinx. The :ref:`dependency tables <DEP>` are generated from the
     requirements files and list the licenses. The report pages show each testsuite, source file and module.
   * The extra ``doc`` needs Python 3.13 or later, because it requires Sphinx 9.2.


.. _NEWS/v0.8.1:

Version 0.8.1
=============

.. topic:: :gh:`v0.8.1 - 05.07.2026 <edaa-org/pyEDAA.OSVVM/releases/v0.8.1>`

   .. rubric:: Changes

   * Bumped dependencies: pyVHDLModel 0.37 is required.
   * The package has the new variables ``__project_url__``, ``__documentation_url__`` and ``__issue_tracker_url__``.

   .. rubric:: Bug Fixes

   * Added OSVVM's missing TCL variable ``Supports2019Generics``, and a property of the same name on ``OsvvmVariables``.

   .. rubric:: Documentation

   * The PDF is built with LuaLaTeX and Unicode fonts.


.. _NEWS/v0.8.0:

Version 0.8.0
=============

.. topic:: :gh:`v0.8.0 - 05.07.2026 <edaa-org/pyEDAA.OSVVM/releases/v0.8.0>`

   .. rubric:: Changes

   * Sphinx directive ``osvvm:build-summary``: improved the rendering of test suites. In a PDF, the table is on
     landscape pages.

   .. rubric:: Bug Fixes

   * Fixes for the latest version of OSVVM-Scripts: the TCL variable ``OsvvmDevDeriveArchitectures`` is known, and the
     TCL procedure ``CreateOsvvmScriptSettingsPkg`` is ignored instead of raising an exception.


.. _NEWS/v0.7.0:

Version 0.7.0
=============

.. topic:: :gh:`v0.7.0 - 23.03.2026 <edaa-org/pyEDAA.OSVVM/releases/v0.7.0>`

   .. rubric:: New Features

   * More of OSVVM's TCL variables are known: ``OsvvmVersion``, ``CreateVti`` and the feature flags
     ``Supports2019Interface``, ``Supports2019ImpureFunctions``, ``Supports2019FilePath``, ``Supports2019AssertApi`` and
     ``Supports2019Integer64Bits``. ``OsvvmVariables`` has a parameter for the version and for each feature flag.
   * A first implementation of the TCL procedure ``FindOsvvmSettingsDirectory``: it returns the current directory. This
     doesn't work in all cases.
   * The version of a YAML report's data structure is read and checked. ``BuildSummaryDocument`` has the new property
     ``Version``.

   .. rubric:: Breaking Changes

   * ⚠️ :mod:`pyEDAA.OSVVM.Build`: the duration of a build is read from the YAML field ``ElapsedTime`` instead of
     ``Elapsed``. A report without ``ElapsedTime`` raises ``UnittestException``.
   * ⚠️ :mod:`pyEDAA.OSVVM.Project.TCL`: ``osvvmVersion`` is the new first parameter of ``OsvvmVariables``. Pass the
     parameters as keyword arguments.

   .. rubric:: Bug Fixes

   * An exception raised in deeply nested files (Python and TCL calling each other) reaches the caller.
   * Reading the property ``Context.LastException`` doesn't clear the exception any more. The new method
     ``Context.ClearLastException()`` returns and clears it.
   * The error message for a faulty TCL file contains the file's full path.

   .. rubric:: Documentation

   * The documentation is also generated as PDF.


.. _NEWS/v0.6.1:

Version 0.6.1
=============

.. topic:: :gh:`v0.6.1 - 20.01.2026 <edaa-org/pyEDAA.OSVVM/releases/v0.6.1>`

   Maintenance release: bumped dependencies.


.. _NEWS/v0.6.0:

Version 0.6.0
=============

.. topic:: :gh:`v0.6.0 - 11.01.2026 <edaa-org/pyEDAA.OSVVM/releases/v0.6.0>`

   .. rubric:: New Features

   * **XDC constraint files:** an EDA² extension of OSVVM's ``*.pro`` format links constraint files to an HDL source
     file.

     * New TCL procedure ``ConstraintFile``: ``analyze myFile.vhdl [ConstraintFile myFile.xdc]``.
     * New TCL procedures ``ScopeToRef`` and ``ScopeToCell``. They bind a constraint file to a reference or to a cell in
       Vivado: ``analyze myFile.vhdl [ConstraintFile myFile.xdc [ScopeToRef Counter]]``.
     * The new property ``VHDLSourceFile.AssociatedFiles`` returns the linked files.

   * A ``Testcase`` has the fields OSVVM adds to its YAML reports: the number of disabled warnings, errors and fatal
     errors, the number of requirements (total, passed, failed) and the functional coverage.
   * Python 3.14 is supported.

   .. rubric:: Breaking Changes

   * ⚠️ The module ``pyEDAA.OSVVM.TestsuiteSummary`` is renamed to :mod:`pyEDAA.OSVVM.Build`. Change the import.
   * ⚠️ The property ``OsvvmVariables.VHDlversion`` is renamed to ``VHDLVersion``.

   .. rubric:: Changes

   * Sphinx directive ``osvvm:build-summary``: improved the generated table.
   * More parameter checks, and better error messages, which show the root cause.

   .. rubric:: Bug Fixes

   * The CSS file of the Sphinx extension is part of the installed package.
   * :mod:`pyEDAA.OSVVM.Sphinx` and the extension sphinx_reports can be used together: the CSS file of sphinx_reports
     was missing.

   .. rubric:: Documentation

   * Many new doc-strings: the documentation coverage increased from 30 % to about 75 %.


.. _NEWS/2025:

2025
****


.. _NEWS/v0.5.0:

Version 0.5.0
=============

.. topic:: :gh:`v0.5.0 - 05.06.2025 <edaa-org/pyEDAA.OSVVM/releases/v0.5.0>`

   .. rubric:: New Features

   * **Reading AlertLogs:** :mod:`pyEDAA.OSVVM.AlertLog` reads OSVVM's AlertLog hierarchies in YAML format.
   * **Reading test suites:** OSVVM's build reports in YAML format are read into the data model of pyEDAA.Reports.
     Reports in XML format (Ant + JUnit) are read by pyEDAA.Reports, which is a new requirement.
   * :mod:`pyEDAA.OSVVM.Sphinx` is a new Sphinx extension with the domain ``osvvm``. Its directive
     ``osvvm:build-summary`` shows a build report as a table.

   .. rubric:: Breaking Changes

   * ⚠️ The processor for ``*.pro`` files moved to :mod:`pyEDAA.OSVVM.Project`. Change the imports:

     * ``pyEDAA.OSVVM.Environment`` |rarr| :mod:`pyEDAA.OSVVM.Project`
     * ``pyEDAA.OSVVM.Procedures`` |rarr| :mod:`pyEDAA.OSVVM.Project.Procedures`
     * ``pyEDAA.OSVVM.TCL`` |rarr| :mod:`pyEDAA.OSVVM.Project.TCL`

   .. rubric:: Documentation

   * New pages for AlertLogs and for the directive ``osvvm:build-summary``; new usage examples.


.. _NEWS/v0.4.0:

Version 0.4.0
=============

.. topic:: :gh:`v0.4.0 - 18.03.2025 <edaa-org/pyEDAA.OSVVM/releases/v0.4.0>`

   .. rubric:: New Features

   * The new program :program:`pyedaa-osvvm` reads and shows OSVVM projects. It reads ``*.pro`` files, regression files
     (TCL) or TCL code from STDIN.
   * ``OsvvmProFileProcessor`` has the new methods ``LoadIncludeFile()``, ``LoadBuildFile()`` and
     ``LoadRegressionFile()``. ``EvaluateTclCode()`` executes TCL code given as a string.
   * ``Context.ToProject()`` converts the collected information to a ``Project``.
   * The option ``NoNullRangeWarning`` of ``analyze`` is supported, and is a property of ``VHDLSourceFile``.
   * ``Project`` and ``Build`` have the new property ``IncludedFiles``.

   .. rubric:: Breaking Changes

   * ⚠️ ``OsvvmProFileProcessor.LoadProFile()`` is removed. Use ``LoadBuildFile()`` or ``LoadIncludeFile()``.


.. _NEWS/v0.3.0:

Version 0.3.0
=============

.. topic:: :gh:`v0.3.0 - 17.03.2025 <edaa-org/pyEDAA.OSVVM/releases/v0.3.0>`

   .. rubric:: New Features

   * The data model of an OSVVM project has the new classes ``Project`` and ``Build``. ``Context.BeginBuild()`` and
     ``Context.EndBuild()`` start and end a build.
   * New TCL procedure ``BuildName``: it sets the name of a build, e.g. ``build library.pro [BuildName PoC]``.

   .. rubric:: Breaking Changes

   * ⚠️ The module ``pyEDAA.OSVVM.Tcl`` is renamed to ``pyEDAA.OSVVM.TCL``.
   * ⚠️ The properties ``Library`` and ``Libraries`` of ``Context`` are renamed to ``VHDLLibrary`` and
     ``VHDLLibraries``.

   .. rubric:: Changes

   * A TCL error is raised as ``OSVVMException``.

   .. rubric:: Documentation

   * Started to describe the project model and the TCL procedures.


.. _NEWS/v0.2.1:

Version 0.2.1
=============

.. topic:: :gh:`v0.2.1 - 08.03.2025 <edaa-org/pyEDAA.OSVVM/releases/v0.2.1>`

   .. rubric:: Bug Fixes

   * Fixed the package's version number: v0.2.0 still contained ``0.1.0``.


.. _NEWS/v0.2.0:

Version 0.2.0
=============

.. topic:: :gh:`v0.2.0 - 08.03.2025 <edaa-org/pyEDAA.OSVVM/releases/v0.2.0>`

   .. rubric:: New Features

   * New TCL procedures ``SetVHDLVersion`` and ``GetVHDLVersion``.
   * The objects of the data model know their parent, e.g. a ``VHDLSourceFile`` knows its ``VHDLLibrary``.
   * The constructors of the data model accept more optional parameters and check them.

   .. rubric:: Breaking Changes

   * ⚠️ The class ``Library`` is renamed to ``VHDLLibrary``.


.. _NEWS/v0.1.0:

Version 0.1.0
=============

.. topic:: :gh:`v0.1.0 - 08.03.2025 <edaa-org/pyEDAA.OSVVM/releases/v0.1.0>`

   The first release. Before, OSVVM's ``*.pro`` files were read by :external+prj:doc:`pyEDAA.ProjectModel <index>`.
   OSVVM's file format became more complicated and OSVVM added more data formats, so this code became a package of its
   own: pyEDAA.OSVVM, a new member of the :gh:`EDA² <edaa-org>` packages in the namespace ``pyEDAA`` at PyPI.

   .. rubric:: New Features

   * **Reading** ``*.pro`` **files:** a TCL environment, which is compatible to OSVVM-Scripts, executes OSVVM's
     ``*.pro`` files. The TCL procedures, e.g. ``build``, ``library``, ``analyze`` and ``simulate``, are implemented in
     Python.
   * The VHDL libraries, source files, test suites and test cases found in the files are collected in a data model.
