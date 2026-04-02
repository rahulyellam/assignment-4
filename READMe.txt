CSP-Based Problem Solving Programs
 Title

Implementation of Constraint Satisfaction Problems (CSP) in Python

 Description

This project consists of multiple programs that solve classic Artificial Intelligence problems using the Constraint Satisfaction Problem (CSP) approach.

The problems included are:

Map Coloring (Australia)
Map Coloring (Telangana Districts)
Sudoku Solver
Cryptarithmetic Puzzle (SEND + MORE = MONEY)

Each problem is solved using appropriate techniques such as backtracking, constraint checking, and brute-force search.

 Concepts Used
Constraint Satisfaction Problem (CSP)
Variables, Domains, Constraints
Backtracking Algorithm
Brute-force Search
Recursion
 Programs Included
1)Australia Map Coloring
Assigns colors to 7 states
Ensures no adjacent states share the same color
Uses brute-force combination checking
2) Telangana Map Coloring
Colors 33 districts of Telangana
Uses backtracking for efficient solving
Ensures neighboring districts have different colors
3) Sudoku Solver
Solves a 9×9 Sudoku puzzle
Fills empty cells using numbers 1–9
Ensures:
No repetition in row
No repetition in column
No repetition in 3×3 grid
4) Cryptarithmetic Puzzle
Solves: SEND + MORE = MONEY
Assigns unique digits to each letter
Ensures valid arithmetic solution
 How the Programs Work
Problem	Technique Used	Approach
Map Coloring (Australia)	Brute-force	Try all combinations
Map Coloring (Telangana)	Backtracking	Recursive constraint solving
Sudoku	Backtracking	Fill cells with validation
Cryptarithm	Permutations	Check all digit assignments
 How to Run
Make sure Python 3 is installed
Save each program in separate files:
australia_map.py
telangana_map.py
sudoku.py
cryptarithm.py
Run using terminal:
python australia_map.py
python telangana_map.py
python sudoku.py
python cryptarithm.py