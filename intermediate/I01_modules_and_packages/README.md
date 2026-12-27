# I01 · Modules and packages

[Intermediate](../README.md) · [Previous · Foundations](../../foundations/README.md) · [Next](../I02_object_oriented_programming/README.md)

## Build a small reporting package that can be imported without writing files or printing

A module is a file Python can import. Importing runs its top-level statements once per process. A package groups modules behind a shared name. Start with standard library modules, then split a small project into files.

Use a separate, reusable calculation module and keep demonstrations inside a main guard. Run the grader from the repository root. In this module only, helpers you create belong beside the starter or in the named subfolder. Avoid naming files after library modules such as math or json.

Run `python grader.py I01` for the module. Write code under each TODO. Self-checks are console reminders. Use the linked Python 3.12 readings for syntax.

## 01 · Import a module

[exercise_01_import_a_module.py](exercise_01_import_a_module.py) · [Study](https://docs.python.org/3.12/tutorial/modules.html) · `python grader.py I01 01`

Importing a module gives access to its public names through a dot.

Use the exact names below. Keep interactive calls under a main guard.

1. Import math under its own name and define distance(x, y) for a point measured from the origin.
2. Use math.hypot to return the straight-line distance as a number.

**Self-check** · Coordinates 3 and 4 give 5. The origin gives 0.

## 02 · Import one name

[exercise_02_import_one_name.py](exercise_02_import_one_name.py) · [Study](https://docs.python.org/3.12/library/statistics.html) · `python grader.py I01 02`

A direct import makes one object available without a module prefix.

Use the exact names below. Keep interactive calls under a main guard.

1. Import median from statistics and expose middle(values) for a list of numbers.
2. Return the median without modifying the list. Return None for no readings.

**Self-check** · Unsorted [9,1,3] gives 3. The middle of [1,4] is 2.5.

## 03 · Module aliases

[exercise_03_module_aliases.py](exercise_03_module_aliases.py) · [Study](https://docs.python.org/3.12/library/json.html) · `python grader.py I01 03`

An alias changes how you refer to a module inside one file.

Use the exact names below. Keep interactive calls under a main guard.

1. Import json under the name codec. Define decode(text) to read a JSON object.
2. Return the decoded dictionary. Raise ValueError for any other top-level type or malformed text.

**Self-check** · An object with one key keeps that key. An array is invalid.

## 04 · Reuse a standard container

[exercise_04_reuse_a_standard_container.py](exercise_04_reuse_a_standard_container.py) · [Study](https://docs.python.org/3.12/library/collections.html) · `python grader.py I01 04`

A standard library class can replace repeated loops over a collection.

Use the exact names below. Keep interactive calls under a main guard.

1. Import Counter from collections. Define inventory(words) for a list of item names.
2. Return a Counter of lowercase names, keeping repeated and empty names.

**Self-check** · Tea and TEA contribute to one count of 2. An empty list gives an empty Counter.

## 05 · Paths without file access

[exercise_05_paths_without_file_access.py](exercise_05_paths_without_file_access.py) · [Study](https://docs.python.org/3.12/library/pathlib.html) · `python grader.py I01 05`

A path object can describe a location without creating anything.

Use the exact names below. Keep interactive calls under a main guard.

1. Define report_name(path) for a string or pathlib.Path. Change only the last suffix to .json.
2. Return a Path in the same directory. Leave the filesystem unchanged.

**Self-check** · logs/april.raw.csv becomes logs/april.raw.json. A suffixless name gains .json.

## 06 · Safe script entry

[exercise_06_safe_script_entry.py](exercise_06_safe_script_entry.py) · [Study](https://docs.python.org/3.12/library/__main__.html) · `python grader.py I01 06`

Importing a file should not trigger its command-line demonstration.

Use the exact names below. Keep interactive calls under a main guard.

1. Define main() that prints the single line Report ready and takes no arguments.
2. Use a main guard so running the file directly calls main once while import stays silent.

**Self-check** · Run the starter directly for one line. Importing should display nothing.

## 07 · Create a helper module

[exercise_07_create_a_helper_module.py](exercise_07_create_a_helper_module.py) · [Study](https://docs.python.org/3.12/tutorial/modules.html) · `python grader.py I01 07`

A sibling module lets two programs share one calculation.

Use the exact names below. Keep interactive calls under a main guard.

1. Create fees.py beside the starter with fee(units) returning 2 per unit for nonnegative integers.
2. Import fee into this file. Define invoice(units) returning the fee plus a flat 3.

**Self-check** · Four units cost 11 including the fixed charge. Zero units cost 3.

## 08 · Build a package

[exercise_08_build_a_package.py](exercise_08_build_a_package.py) · [Study](https://docs.python.org/3.12/tutorial/modules.html#packages) · `python grader.py I01 08`

A regular package is a directory with an __init__.py file. Related modules live inside it.

Use the exact names below. Keep interactive calls under a main guard.

1. Create a folder named desk beside this file with an empty __init__.py and a labels.py module. Define clean(text) there to trim and lowercase a name.
2. Import clean from desk.labels into the starter. Define badge(text) returning the cleaned name surrounded by square brackets.

**Self-check** · A padded name Jo becomes [jo]. Blank input gives [].

## 09 · Package interface

[exercise_09_package_interface.py](exercise_09_package_interface.py) · [Study](https://docs.python.org/3.12/tutorial/modules.html#intra-package-references) · `python grader.py I01 09`

A package can expose a public operation that uses a sibling internally.

Use the exact names below. Keep interactive calls under a main guard.

1. Keep desk.labels from exercise 08. Create desk/summary.py with names(items). Use a relative import of clean to normalize each string and drop empty results.
2. Expose names in desk/__init__.py and import it from desk in this starter. Return cleaned names in order with duplicates.

**Self-check** · Inputs " A ", " " and "a" produce ["a","a"]. Recheck exercise 08 after the change.

## 10 · Project portable report

[exercise_10_project_portable_report.py](exercise_10_project_portable_report.py) · [Study](https://docs.python.org/3.12/library/json.html) · `python grader.py I01 10`

Separate the reusable package from the script that invokes it. Complete exercises 08 and 09 first.

Use the exact names below. Keep interactive calls under a main guard.

1. Add desk/report.py with build(items). Use the package normalization rules and return a dictionary with count of nonblank entries and unique count of distinct cleaned names.
2. Import build into this file. Define render(items) returning that report as a JSON string. Importing the starter must stay silent.

**Self-check** · For "Web", " web " and "" expect count 2 and unique 1. An empty list has both counts zero.
