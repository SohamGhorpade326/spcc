# Macro Processor

1. What is Macro?

Macro:

Short form for repeated code.

Instead of writing same instructions again and again,
we define macro once and call it many times.

Example:

INCR A,B

may expand into:

LDA A
ADD B
STA A
2. What is Macro Processor?

Macro Processor:

Expands macro calls into actual code

Compiler/assembler later processes expanded code.

3. Goal of This Program

This program performs:

Macro Processor Pass 1

Tasks:
✔ Detect macro definitions
✔ Create DEFTAB
✔ Create NAMETAB

It does NOT expand macros yet.

4. Input Program

Your code contains:

program = [

This stores assembly-like program.

5. First Macro
MACRO INCR &P1,&P2
LDA &P1
ADD &P2
STA &P1
MEND

Macro name:

INCR

Parameters:

&P1 , &P2
6. Meaning of INCR Macro

Invocation:

INCR A,B

expands into:

LDA A
ADD B
STA A
7. Second Macro
MACRO SUBR &A,&B

Performs subtraction.

Example:

SUBR X,Y

expands into:

LDA X
SUB Y
STA X
8. Macro Calls

Program later contains:

INCR A,B
SUBR X,Y

These are:

Macro Invocations
9. Important Tables

Program creates:

NAMETAB
DEFTAB

Very important viva topic.

10. DEFTAB
DEFTAB = []

Stores:

Complete Macro Definitions

Including:

header
body
MEND
11. NAMETAB
NAMETAB = []

Stores:

Macro name
Start index in DEFTAB
End index in DEFTAB

Acts like:

Index table
12. Main Processing Loop
while i < len(program):

Reads program:

Line by line
13. Read Current Line
line = program[i]

Gets current statement.

14. Detect MACRO
if line.startswith("MACRO"):

Checks:

Is macro definition starting?
15. Split Header
parts = line.split()

For:

MACRO INCR &P1,&P2

Result:

["MACRO","INCR","&P1,&P2"]
16. Extract Macro Name
macro_name = parts[1]

Stores:

INCR
17. Start Index
start_index = len(DEFTAB)

Important concept.

It stores:

Where macro starts inside DEFTAB

Initially:

0
18. Store Header in DEFTAB
DEFTAB.append(line)

DEFTAB now:

Index	Entry
0	MACRO INCR &P1,&P2
19. Move to Next Line
i += 1
20. Store Macro Body
while program[i] != "MEND":

Loop continues until:

MEND
21. Add Body Statements
DEFTAB.append(program[i])

Stores:

LDA &P1
ADD &P2
STA &P1
22. Store MEND
DEFTAB.append("MEND")

Marks:

End of macro
23. End Index
end_index = len(DEFTAB)-1

Stores:

Last line index in DEFTAB
24. Store NAMETAB Entry
NAMETAB.append([
    macro_name,
    start_index,
    end_index
])

For INCR:

["INCR",0,4]

Meaning:

INCR definition starts at DEFTAB[0]
ends at DEFTAB[4]
# Generate NAMETAB and DEFTAB

# ---------------- INPUT PROGRAM ----------------

program = [

    "MACRO INCR &P1,&P2",
    "LDA &P1",
    "ADD &P2",
    "STA &P1",
    "MEND",

    "MACRO SUBR &A,&B",
    "LDA &A",
    "SUB &B",
    "STA &A",
    "MEND",

    "START",
    "INCR A,B",
    "SUBR X,Y",
    "END"
]


# ---------------- TABLES ----------------

NAMETAB = []
DEFTAB = []


# ---------------- PROCESS ----------------

i = 0

while i < len(program):

    line = program[i]

    # MACRO FOUND
    if line.startswith("MACRO"):

        parts = line.split()

        macro_name = parts[1]

        start_index = len(DEFTAB)

        # store header in DEFTAB
        DEFTAB.append(line)

        i += 1

        # store macro body
        while program[i] != "MEND":

            DEFTAB.append(program[i])

            i += 1

        DEFTAB.append("MEND")

        end_index = len(DEFTAB) - 1

        # store in NAMETAB
        NAMETAB.append([
            macro_name,
            start_index,
            end_index
        ])

    i += 1


# ---------------- DISPLAY NAMETAB ----------------

print("\nNAMETAB\n")

print("Macro Name\tStart\tEnd")

for row in NAMETAB:

    print(row[0],
          "\t\t",
          row[1],
          "\t",
          row[2])


# ---------------- DISPLAY DEFTAB ----------------

print("\nDEFTAB\n")

for i in range(len(DEFTAB)):

    print(i,
          "\t",
          DEFTAB[i])
