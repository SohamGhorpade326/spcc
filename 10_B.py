# Generate D Record, R Record

2. Important Terms
Term	Meaning
EXTDEF	Symbols defined here
EXTREF	Symbols referenced externally
D Record	Define record
R Record	Reference record
3. Input Program
PG1 START 0000
EXTDEF A, B
EXTREF C, D
ADD ABC
A SUB PQR
ADD ABC1
B MUL ABC
END
4. EXTDEF
EXTDEF A, B

Meaning:

A and B are exported symbols

Other modules can use them.

5. EXTREF
EXTREF C, D

Meaning:

C and D defined elsewhere

Current module references them.

6. Variables
LOCCTR
location_counter = 0

Tracks current address.

extdef List
extdef = []

Stores EXTDEF symbols.

extref List
extref = []

Stores EXTREF symbols.

Symbol Table
symbol_table = {}

Stores:

label → address
7. START Processing
if "START" in line:

Initializes:

LOCCTR = 0000
8. EXTDEF Processing
elif words[0] == "EXTDEF":

Stores:

A,B

inside extdef list.

9. EXTREF Processing
elif words[0] == "EXTREF":

Stores:

C,D

inside extref list.

10. Label Detection
if len(words) == 3:

Means:

label present

Example:

A SUB PQR
11. Store Symbol Address
symbol_table[label] =
hex(location_counter)

Suppose LOCCTR:

0003

Then:

A → 000003
12. Instruction Size
location_counter += 3

Every SIC instruction:

3 bytes
TRACE STEP-BY-STEP
ADD ABC

LOCCTR:

0000

No label.

After instruction:

0003
A SUB PQR

Label:

A

Store:

A → 000003

Then:

LOCCTR = 0006
ADD ABC1

After:

0009
B MUL ABC

Store:

B → 000009

Then:

LOCCTR = 000C
FINAL SYMBOL TABLE
Symbol	Address
A	000003
B	000009
13. D Record Generation
d_record = "D"

Format:

D^symbol^address
For Symbol A
D^A^000003
Final D Record
D^A^000003^B^000009

Meaning:

Symbols exported by this module
14. R Record Generation
r_record = "R"

Format:

R^symbol
Final R Record
R^C^D

Meaning:

Symbols required from other modules
15. Output
D RECORD

D^A^000003^B^000009

R RECORD

R^C^D
IMPORTANT VIVA QUESTIONS
Q1. What is EXTDEF?

Defines external symbols.

Q2. What is EXTREF?

References external symbols.

Q3. What is D Record?

Stores external definitions.

Q4. What is R Record?

Stores external references.

Q5. Why linking loader needed?

To resolve external symbols.

Q6. What is local symbol table?

Stores labels and addresses within module.

Q7. Why LOCCTR used?

Track addresses.
##
# and Local Symbol Table

# ---------------- INPUT ASM PROGRAM ----------------

program = [

    "PG1 START 0000",
    "EXTDEF A, B",
    "EXTREF C, D",
    "ADD ABC",
    "A SUB PQR",
    "ADD ABC1",
    "B MUL ABC",
    "END"
]


# ---------------- VARIABLES ----------------

location_counter = 0

extdef = []

extref = []

symbol_table = {}


# ---------------- PROCESS ----------------

for line in program:

    words = line.replace(",", "").split()

    # START
    if "START" in line:

        location_counter = int(words[2], 16)

    # EXTDEF
    elif words[0] == "EXTDEF":

        extdef = words[1:]

    # EXTREF
    elif words[0] == "EXTREF":

        extref = words[1:]

    # END
    elif words[0] == "END":

        break

    else:

        # label present
        if len(words) == 3:

            label = words[0]

            symbol_table[label] = \
                hex(location_counter)[2:].zfill(6).upper()

        # each instruction = 3 bytes
        location_counter += 3


# ---------------- D RECORD ----------------

d_record = "D"

for symbol in extdef:

    if symbol in symbol_table:

        d_record += "^" + symbol + "^" + symbol_table[symbol]


# ---------------- R RECORD ----------------

r_record = "R"

for symbol in extref:

    r_record += "^" + symbol


# ---------------- OUTPUT ----------------

print("\nD RECORD\n")

print(d_record)

print("\nR RECORD\n")

print(r_record)


# ---------------- LOCAL SYMBOL TABLE ----------------

print("\nLocal Symbol Table\n")

print("Symbol Name\tValue")

for symbol in symbol_table:

    print(symbol,
          "\t\t",
          symbol_table[symbol])
