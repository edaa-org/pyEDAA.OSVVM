# ==================================================================================================================== #
#              _____ ____    _        _      ___  ______     ____     ____  __                                         #
#  _ __  _   _| ____|  _ \  / \      / \    / _ \/ ___\ \   / /\ \   / /  \/  |                                        #
# | '_ \| | | |  _| | | | |/ _ \    / _ \  | | | \___ \\ \ / /  \ \ / /| |\/| |                                        #
# | |_) | |_| | |___| |_| / ___ \  / ___ \ | |_| |___) |\ V /    \ V / | |  | |                                        #
# | .__/ \__, |_____|____/_/   \_\/_/   \_(_)___/|____/  \_/      \_/  |_|  |_|                                        #
# |_|    |___/                                                                                                         #
# ==================================================================================================================== #
# Authors:                                                                                                             #
#   Patrick Lehmann                                                                                                    #
#                                                                                                                      #
# License:                                                                                                             #
# ==================================================================================================================== #
# Copyright 2025-2026 Electronic Design Automation Abstraction (EDA²)                                                  #
#                                                                                                                      #
# Licensed under the Apache License, Version 2.0 (the "License");                                                      #
# you may not use this file except in compliance with the License.                                                     #
# You may obtain a copy of the License at                                                                              #
#                                                                                                                      #
#   http://www.apache.org/licenses/LICENSE-2.0                                                                         #
#                                                                                                                      #
# Unless required by applicable law or agreed to in writing, software                                                  #
# distributed under the License is distributed on an "AS IS" BASIS,                                                    #
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.                                             #
# See the License for the specific language governing permissions and                                                  #
# limitations under the License.                                                                                       #
#                                                                                                                      #
# SPDX-License-Identifier: Apache-2.0                                                                                  #
# ==================================================================================================================== #
#
"""Tcl procedure tests."""
from contextlib import chdir
from pathlib    import Path
from tempfile   import TemporaryDirectory
from textwrap   import dedent
from tkinter    import TclError

from pyTooling.Common  import firstPair, firstValue, firstItem, firstElement
from pyTooling.Testing import Testcase
from pyTooling.Warning import WarningCollector
from pyVHDLModel       import VHDLVersion

from pyEDAA.OSVVM             import OSVVMException
from pyEDAA.OSVVM.Project     import Context, MissingConstraintFileWarning
from pyEDAA.OSVVM.Project.TCL import OsvvmProFileProcessor, getException

if __name__ == "__main__": # pragma: no cover
	print("ERROR: you called a testcase declaration file as an executable module.")
	print("Use: 'python -m unitest <testcase module>'")
	exit(1)


def BeginBuild(context: Context, buildName: str) -> None:
	try:
		context.BeginBuild(buildName)
	except Exception as ex:  # pragma: no cover
		context.LastException = ex
		raise ex


def EndBuild(context: Context) -> None:
	try:
		context.EndBuild()
	except Exception as ex:  # pragma: no cover
		context.LastException = ex
		raise ex


def throw(context: Context) -> None:
	ex = ValueError("Dummy exception")
	context.LastException = ex
	raise ex


class BasicProcedures(Testcase):
	def test_Build(self) -> None:
		print()
		processor = OsvvmProFileProcessor()

		path = Path("tests/examples/simple/project.pro")

		code = dedent(f"""\
			build {path.as_posix()}
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		self.assertIsNone(context.Build)
		buildName, build = firstPair(context.Builds)
		self.assertEqual("project", buildName)
		self.assertEqual("project", build.Name)
		self.assertEqual(1, len(context.Builds))
		self.assertEqual(2, len(context.IncludedFiles))
		self.assertEqual(path, firstElement(context.IncludedFiles))

		vhdlLibrary = firstValue(build.VHDLLibraries)
		vhdlFile = firstElement(vhdlLibrary.Files)

		self.assertEqual(VHDLVersion.VHDL2019, vhdlFile.VHDLVersion)

	def test_Build_BuildName(self) -> None:
		print()
		processor = OsvvmProFileProcessor()

		path = Path("tests/examples/simple/project.pro")

		code = dedent(f"""\
			build {path.as_posix()} [BuildName {{build}}]
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		self.assertIsNone(context.Build)
		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(1, len(context.Builds))
		self.assertEqual(2, len(context.IncludedFiles))
		self.assertEqual(path, firstElement(context.IncludedFiles))

		vhdlLibrary = firstValue(build.VHDLLibraries)
		vhdlFile = firstElement(vhdlLibrary.Files)

		self.assertEqual(VHDLVersion.VHDL2019, vhdlFile.VHDLVersion)

	def test_Include(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		path = Path("tests/examples/simple/test.pro")

		code = dedent(f"""\
			BeginBuild {{build}}
			include {path.as_posix()}
			EndBuild
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(2, len(context.IncludedFiles))
		self.assertEqual(path, firstElement(context.IncludedFiles))

		vhdlLibrary = firstValue(build.VHDLLibraries)
		vhdlFile = firstElement(vhdlLibrary.Files)

		self.assertEqual(VHDLVersion.VHDL2008, vhdlFile.VHDLVersion)

	def test_Library(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		code = dedent("""\
			BeginBuild {build}
			library lib
			EndBuild
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(1, len(build.VHDLLibraries))

		libraryName, library = firstPair(build.VHDLLibraries)
		self.assertIs(build, library.Build)
		self.assertEqual("lib", libraryName)
		self.assertEqual("lib", library.Name)
		self.assertEqual(0, len(library.Files))

	def test_Analyze1(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		file1 = Path("tests/examples/simple/lib1_file1.vhdl")

		code = dedent(f"""\
			BeginBuild {{build}}
			analyze {file1.as_posix()}
			EndBuild
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(1, len(build.VHDLLibraries))

		libraryName, library = firstPair(build.VHDLLibraries)
		self.assertEqual(library, build.VHDLLibraries["default"])
		self.assertIs(build, library.Build)
		self.assertEqual("default", libraryName)
		self.assertEqual("default", library.Name)
		self.assertEqual(1, len(library.Files))

		vhdlFile = library.Files[0]
		self.assertIs(library, vhdlFile.VHDLLibrary)
		self.assertEqual(file1, vhdlFile.Path)
		self.assertEqual(VHDLVersion.VHDL2008, vhdlFile.VHDLVersion)

	def test_Analyze2(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		file1 = Path("tests/examples/simple/lib1_file1.vhdl")
		file2 = Path("tests/examples/simple/lib1_file2.vhdl")
		files = (file1, file2)

		code = dedent(f"""\
			BeginBuild {{build}}
			analyze {file1.as_posix()}
			analyze {file2.as_posix()}
			EndBuild
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(1, len(build.VHDLLibraries))

		libraryName, library = firstPair(build.VHDLLibraries)
		self.assertIs(library, build.VHDLLibraries["default"])
		self.assertIs(build, library.Build)
		self.assertEqual("default", libraryName)
		self.assertEqual("default", library.Name)
		self.assertEqual(2, len(library.Files))

		for i, file in enumerate(library.Files):
			self.assertEqual(files[i], library.Files[i].Path)
			self.assertIs(library, library.Files[i].VHDLLibrary)

	def test_Library1_Analyze1(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		file1 = Path("tests/examples/simple/lib1_file1.vhdl")

		code = dedent(f"""\
			BeginBuild {{build}}
			library lib
			analyze {file1.as_posix()}
			EndBuild
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(1, len(build.VHDLLibraries))

		libraryName, library = firstPair(build.VHDLLibraries)
		self.assertIs(build, library.Build)
		self.assertIs(library, build.VHDLLibraries["lib"])
		self.assertEqual("lib", libraryName)
		self.assertEqual("lib", library.Name)

		self.assertEqual(1, len(library.Files))
		vhdlFile = library.Files[0]
		self.assertEqual(file1, vhdlFile.Path)
		self.assertEqual(VHDLVersion.VHDL2008, vhdlFile.VHDLVersion)
		self.assertIs(library, vhdlFile.VHDLLibrary)

	def test_Library2_Analyze3(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		file1_1 = Path("tests/examples/simple/lib1_file1.vhdl")
		file2_1 = Path("tests/examples/simple/lib2_file1.vhdl")
		file1_2 = Path("tests/examples/simple/lib1_file2.vhdl")

		code = dedent(f"""\
			BeginBuild {{build}}
			library lib1
			analyze {file1_1.as_posix()}

			library lib2
			analyze {file2_1.as_posix()}

			library lib1
			analyze {file1_2.as_posix()}
			EndBuild
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(2, len(build.VHDLLibraries))

		libraryName, library = firstPair(build.VHDLLibraries)
		self.assertIs(build, library.Build)
		self.assertIs(library, build.VHDLLibraries["lib1"])
		self.assertEqual("lib1", libraryName)
		self.assertEqual("lib1", library.Name)

		self.assertEqual(2, len(library.Files))
		self.assertEqual(file1_1, library.Files[0].Path)
		self.assertEqual(file1_2, library.Files[1].Path)
		self.assertIs(library, library.Files[0].VHDLLibrary)
		self.assertIs(library, library.Files[1].VHDLLibrary)

		library = build.VHDLLibraries["lib2"]
		self.assertIs(build, library.Build)
		self.assertEqual("lib2", library.Name)
		self.assertEqual(1, len(library.Files))
		self.assertEqual(file2_1, library.Files[0].Path)
		self.assertIs(library, library.Files[0].VHDLLibrary)

	def test_Simulate(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		code = dedent("""\
			BeginBuild {build}
			TestName tb
			simulate harness
			EndBuild
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(0, len(build.VHDLLibraries))
		self.assertEqual(1, len(build.Testsuites))

		testsuite = firstValue(build.Testsuites)
		self.assertEqual(1, len(testsuite.Testcases))

		testcase = firstValue(testsuite.Testcases)
		self.assertEqual("tb", testcase.Name)
		self.assertEqual(0, len(testcase.Generics))

	def test_Simulate_Generic(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		code = dedent("""\
			BeginBuild {build}
			TestName tb
			simulate harness [generic param value]
			EndBuild
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(0, len(build.VHDLLibraries))
		self.assertEqual(1, len(build.Testsuites))

		testsuite = firstValue(build.Testsuites)
		self.assertEqual(1, len(testsuite.Testcases))

		testcase = firstValue(testsuite.Testcases)
		self.assertEqual("tb", testcase.Name)
		self.assertEqual(1, len(testcase.Generics))

		genericValue = firstPair(testcase.Generics)
		self.assertEqual("param", genericValue[0])
		self.assertEqual("value", genericValue[1])

	def test_Testsuite(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		code = dedent("""\
			BeginBuild {build}
			TestSuite ts
			EndBuild
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(0, len(build.VHDLLibraries))
		self.assertEqual(1, len(build.Testsuites))

		testsuiteName, testsuite = firstPair(build.Testsuites)
		self.assertEqual("ts", testsuiteName)
		self.assertEqual("ts", testsuite.Name)
		self.assertEqual(0, len(testsuite.Testcases))

	def test_TestName(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		code = dedent("""\
			BeginBuild {build}
			TestName tn
			EndBuild
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(0, len(build.VHDLLibraries))
		self.assertEqual(1, len(build.Testsuites))

		testsuiteName, testsuite = firstPair(build.Testsuites)
		self.assertEqual("default", testsuiteName)
		self.assertEqual("default", testsuite.Name)
		self.assertEqual(1, len(testsuite.Testcases))

		testcaseName, testcase = firstPair(testsuite.Testcases)
		self.assertEqual("tn", testcaseName)
		self.assertEqual("tn", testcase.Name)
		self.assertEqual(0, len(testcase.Generics))

	# def test_Simulate(self) -> None:
	# 	print()
	# 	processor = OsvvmProFileProcessor()
	#
	# 	code = dedent(f"""\
	# 		simulate tb
	# 		""")
	#
	# 	try:
	# 		processor.TCL.eval(code)
	# 	except TclError as ex:
	# 		if str(ex) == "":
	# 			ex = processor.Context.LastException
	# 		raise ex
	#
	# 	context: Context = processor.Context
	#
	# 	self.assertEqual(1, len(context.Libraries))

	def test_RunTest(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(BeginBuild)
		processor.RegisterContextFunctionAsTclProcedure(EndBuild)

		file1 = Path("tests/examples/simple/lib1_file1.vhdl")

		code = dedent(f"""\
			BeginBuild {{build}}
			RunTest {file1.as_posix()} [generic param1 value1] [generic param2 value2]
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		buildName, build = firstPair(context.Builds)
		self.assertEqual("build", buildName)
		self.assertEqual("build", build.Name)
		self.assertEqual(1, len(build.VHDLLibraries))
		self.assertEqual(1, len(build.Testsuites))

		library = firstValue(build.VHDLLibraries)
		self.assertEqual("default", library.Name)
		self.assertEqual(1, len(library.Files))

		vhdlFile = firstItem(library.Files)
		self.assertEqual(file1, vhdlFile.Path)

		testsuite = firstValue(context.Testsuites)
		self.assertEqual("default", testsuite.Name)
		self.assertEqual(1, len(testsuite.Testcases))

		testcase = firstValue(testsuite.Testcases)
		self.assertEqual("lib1_file1", testcase.Name)
		self.assertEqual(2, len(testcase.Generics))
		for i, (param, value) in enumerate(testcase.Generics.items(), start=1):
			self.assertEqual(f"param{i}", param)
			self.assertEqual(f"value{i}", value)


class ProFiles(Testcase):
	def test_AbsolutePath(self) -> None:
		processor = OsvvmProFileProcessor()

		build = processor.LoadBuildFile(Path("tests/examples/simple/project.pro").absolute())

		self.assertListEqual(
			[Path("tests/examples/simple/project.pro"), Path("tests/examples/simple/ipcore/ipcore.pro")],
			list(build.IncludedFiles)
		)
		self.assertListEqual(
			[Path("tests/examples/simple/lib1_file1.vhdl"), Path("tests/examples/simple/lib1_file2.vhdl")],
			[file.Path for file in build.VHDLLibraries["lib1"].Files]
		)

	def test_AbsolutePath_OtherDirectory(self) -> None:
		processor = OsvvmProFileProcessor()
		proFile =   Path("tests/examples/simple/project.pro").absolute()

		with TemporaryDirectory() as directory, chdir(directory):
			build = processor.LoadBuildFile(proFile)

		self.assertListEqual(
			[Path("tests/examples/simple/project.pro"), Path("tests/examples/simple/ipcore/ipcore.pro")],
			list(build.IncludedFiles)
		)
		vhdlFile = firstElement(build.VHDLLibraries["lib2"].Files)
		self.assertEqual(Path("tests/examples/simple/lib2_file1.vhdl"), vhdlFile.Path)

	def test_WorkingDirectory(self) -> None:
		processor = OsvvmProFileProcessor(Context(Path("tests/examples")))

		build = processor.LoadBuildFile(Path("simple/project.pro"))

		self.assertEqual(Path("tests/examples").resolve(), processor.Context.WorkingDirectory)
		self.assertListEqual([Path("simple/project.pro"), Path("simple/ipcore/ipcore.pro")], list(build.IncludedFiles))
		self.assertEqual(Path("simple/lib1_file1.vhdl"), firstElement(build.VHDLLibraries["lib1"].Files).Path)

	def test_WorkingDirectory_NoPath(self) -> None:
		with self.assertRaises(TypeError) as context:
			_ = Context("tests/examples")

		self.assertEqual("Parameter 'workingDirectory' is not of type 'Path'.", str(context.exception))
		self.assertListEqual(["Got type 'str'."], context.exception.__notes__)

	def test_WorkingDirectory_NoDirectory(self) -> None:
		with self.assertRaises(OSVVMException) as context:
			_ = Context(Path("tests/missing"))

		self.assertEqual(f"Working directory '{Path('tests/missing')}' doesn't exist.", str(context.exception))

	def test_TwoProcessors(self) -> None:
		first =  OsvvmProFileProcessor()
		second = OsvvmProFileProcessor()

		first.LoadBuildFile(Path("tests/examples/simple/project.pro"))
		second.LoadBuildFile(Path("tests/examples/simple/test.pro"))

		self.assertIsNot(first.Context, second.Context)
		self.assertListEqual(["project"], list(first.Context.Builds))
		self.assertListEqual(["test"], list(second.Context.Builds))

	def test_BuildAfterError(self) -> None:
		processor = OsvvmProFileProcessor()

		with TemporaryDirectory() as directory:
			proFile = Path(directory).resolve() / "broken.pro"
			proFile.write_text("library lib\nanalyze missing.vhdl", encoding="utf-8")

			with self.subTest("LoadBuildFile"):
				with self.assertRaises(OSVVMException):
					processor.LoadBuildFile(proFile)

				self.assertIsNone(processor.Context.Build)
				self.assertDictEqual({}, processor.Context.Builds)
				self.assertDictEqual({}, processor.Context.VHDLLibraries)

			with self.subTest("build"):
				with self.assertRaises(OSVVMException):
					processor.EvaluateTclCode(f"build {proFile.as_posix()}")

				self.assertDictEqual({}, processor.Context.Builds)

		build = processor.LoadBuildFile(Path("tests/examples/simple/project.pro"))
		self.assertListEqual(["ip", "lib1", "lib2"], sorted(build.VHDLLibraries))

	def test_IncludedFiles(self) -> None:
		processor = OsvvmProFileProcessor()

		processor.EvaluateTclCode(dedent("""\
			build tests/examples/simple/project.pro
			build tests/examples/simple/test.pro
			"""))
		project = processor.Context.ToProject("project")

		examples = Path("tests/examples/simple")
		self.assertListEqual(["project", "test"], list(project.Builds))
		self.assertListEqual(
			[examples / "project.pro", examples / "ipcore/ipcore.pro"],
			list(project.Builds["project"].IncludedFiles)
		)
		self.assertListEqual(
			[examples / "test.pro", examples / "tb/build.pro"],
			list(project.Builds["test"].IncludedFiles)
		)
		self.assertListEqual(processor.Context.IncludedFiles, list(project.IncludedFiles))

	def test_MissingConstraintFile(self) -> None:
		processor = OsvvmProFileProcessor()

		with TemporaryDirectory() as directory, WarningCollector() as warnings:
			path = Path(directory).resolve()
			(path / "file.vhdl").touch()
			(path / "missing.pro").write_text("analyze file.vhdl [ConstraintFile file.xdc]", encoding="utf-8")

			build = processor.LoadBuildFile(path / "missing.pro")

		self.assertEqual(1, len(warnings))
		self.assertIsInstance(warnings[0], MissingConstraintFileWarning)
		self.assertEqual(f"Constraint file '{path / 'file.xdc'}' can't be found.", str(warnings[0]))
		self.assertEqual(path / "file.xdc", warnings[0].Path)

		vhdlFile = firstElement(build.VHDLLibraries["default"].Files)
		self.assertEqual(Path("file.xdc"), firstElement(vhdlFile.AssociatedFiles).Path)


class SetterGatter(Testcase):
	def test_SetVHDLVersion(self) -> None:
		print()
		processor = OsvvmProFileProcessor()

		code = dedent("""\
			SetVHDLVersion 2019
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		context: Context = processor.Context

		self.assertIs(VHDLVersion.VHDL2019, context.VHDLVersion)

	def test_GetVHDLVersion(self) -> None:
		print()
		processor = OsvvmProFileProcessor()

		code = dedent("""\
			set vhdlVersion [GetVHDLVersion]
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		self.assertEqual(2008, processor["vhdlVersion"])

	def test_SetVHDLVersion_GetVHDLVersion(self) -> None:
		print()
		processor = OsvvmProFileProcessor()

		code = dedent("""\
			set vhdlVersion [GetVHDLVersion]

			SetVHDLVersion 1987
			set vhdlVersion_1987 [GetVHDLVersion]

			SetVHDLVersion 1993
			set vhdlVersion_1993 [GetVHDLVersion]

			SetVHDLVersion 2002
			set vhdlVersion_2002 [GetVHDLVersion]

			SetVHDLVersion 2008
			set vhdlVersion_2008 [GetVHDLVersion]

			SetVHDLVersion 2019
			set vhdlVersion_2019 [GetVHDLVersion]
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		self.assertEqual(2008, processor["vhdlVersion"])
		for version in (1987, 1993, 2002, 2008, 2019):
			self.assertEqual(version, processor[f"vhdlVersion_{version}"])


class Helper(Testcase):
	def test_FileExists(self) -> None:
		print()
		processor = OsvvmProFileProcessor()

		file1 = Path("tests/examples/simple/project.pro")
		file2 = Path("tests/examples/simple/project.orp")

		code = dedent(f"""\
    	set exists  [FileExists {file1.as_posix()}]
    	set missing [FileExists {file2.as_posix()}]
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		self.assertEqual(1, processor["exists"])
		self.assertEqual(0, processor["missing"])

	def test_DirectoryExists(self) -> None:
		print()
		processor = OsvvmProFileProcessor()

		dir1 = Path("tests/examples/simple/")
		dir2 = Path("tests/examples/simple")
		dir3 = Path("tests/example/simple")

		code = dedent(f"""\
				set exists1 [DirectoryExists {dir1.as_posix()}]
				set exists2 [DirectoryExists {dir1.as_posix()}]
				set missing [DirectoryExists {dir3.as_posix()}]
				""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)

		self.assertEqual(1, processor["exists1"])
		self.assertEqual(1, processor["exists2"])
		self.assertEqual(0, processor["missing"])


class NoOperation(Testcase):
	def test_Exception(self) -> None:
		print()
		processor = OsvvmProFileProcessor()
		processor.RegisterContextFunctionAsTclProcedure(throw)

		code = dedent("""\
			throw
			""")

		with self.assertRaises(ValueError) as ex:
			try:
				processor.TCL.eval(code)
			except TclError as e:
				raise getException(e, processor.Context)

	def test_Puts(self) -> None:
		print()
		processor = OsvvmProFileProcessor()

		code = dedent("""\
			puts {Hello World}
			""")

		try:
			processor.TCL.eval(code)
		except TclError as ex:
			raise getException(ex, processor.Context)
