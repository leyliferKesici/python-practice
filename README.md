# Python Practice

A collection of Python 3 exercises from my coursework and independent practice. The original comments and prompts are in Turkish.

| Topic | What I practiced |
| --- | --- |
| [Basics](01-basics) | Data types, age calculations and VAT |
| [Loops](02-loops) | Iteration, nested loops and control flow |
| [Functions](03-functions) | Built-in functions, scope and custom functions |
| [Files](04-files) | Reading and writing UTF-8 text files |
| [Grade calculator](05-mini-project/grade_calculator.py) | Weighted grades and student lookup |

## Try the grade calculator

From the repository root in PowerShell, run:

    python 05-mini-project/grade_calculator.py

Enter Ada, 70, 90 and Ada on separate lines. The midterm counts for 40% and the final for 60%. The expected result is 82.0 (BB).

For the file exercise, run these commands from the repository root so the script can find ornek.txt:

    cd 04-files
    python file_operations.py
    cd ..

This exercise overwrites yeni.txt, yeni_icerik.txt and with_dosya_yazma.txt.

## Review checklist

Eleven scripts completed a sample run each. This checks basic execution only.

- [ ] [Tuple indexing](review/variables.py) raises TypeError when using a pair of indices.
- [ ] [Conditions](review/conditions.py) compares a string from input with an integer.
- [ ] The grade calculator prints a literal placeholder when the student name does not match.

[Original filenames](SOURCES.md)
