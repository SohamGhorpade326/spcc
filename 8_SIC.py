# SIC Assembler
# H Record, E Record and Symbol Table
Everything revolves around:

LOCCTR (Location Counter)

LOCCTR means:

Current memory address
5. Start Address

First line:

PG2 START 1000

Meaning:

program name = PG2
start memory address = 1000 (hex)

So:

LOCCTR = 1000

Initially.

6. Important Rule

Every SIC instruction size:

3 bytes

So every instruction increases LOCCTR by:

+3
7. Let’s Trace Line by Line
Line 1
PG2 START 1000

Meaning:

Program starts at address 1000

So:

LOCCTR = 1000
8. Line 2
JMP ADD1

JMP is opcode.

Instruction size:

3 bytes

So:

LOCCTR = 1000 + 3 = 1003
9. Line 3
JMP ADD2

Again:

+3 bytes

Now:

LOCCTR = 1006
10. Line 4
ADD1 LDA #1020

Here:

ADD1

is LABEL.

Very important.

Current LOCCTR:

1006

So symbol table stores:

ADD1 → 1006

Then LDA instruction:

+3 bytes

Now:

LOCCTR = 1009
11. Line 5
STA #3040

Again opcode:

+3

Now:

LOCCTR = 100C

(hexadecimal counting)

12. Line 6
ADD2 LDA #1004

Label:

ADD2

Current LOCCTR:

100C

Store:

ADD2 → 100C

Then:

+3 bytes

Now:

LOCCTR = 100F
13. Line 7
DATA1 BYTE C='ABC'

Label:

DATA1

Store:

DATA1 → 100F

Now understand BYTE carefully.

14. What BYTE Means
BYTE C='ABC'

means:
Store characters:

A B C

Each character:

1 byte

So:

ABC = 3 bytes

Therefore:

LOCCTR = 100F + 3 = 1012
15. Line 8
DATA2 EQU 10

Very important.

EQU means:

Just assign value

NO memory allocated.

So:

DATA2 → 10

But:

LOCCTR DOES NOT CHANGE

Still:

1012
16. Line 9
END

Program finished.

Final:

LOCCTR = 1012
17. Program Length Calculation

Formula:

Program Length =
Final LOCCTR - Start Address

So:

1012 - 1000 = 12

(hexadecimal)

Thus:

Program Length = 000012
18. SYMBOL TABLE

Now understand symbol table.

It stores:

Labels and addresses

Final table:

Symbol	Address
ADD1	1006
ADD2	100C
DATA1	100F
DATA2	10
19. HEADER RECORD

Format:

H^ProgramName^StartAddress^Length

Your output:

H^PG2^001000^000012

Meaning:

Part	Meaning
H	Header
PG2	Program name
001000	Start address
000012	Program length
20. END RECORD

Format:

E^StartAddress

Your output:

E^001000

Meaning:

Start execution from 1000

##

# INPUT PROGRAM

program = [

    "PG2 START 1000",
    "JMP ADD1",
    "JMP ADD2",
    "ADD1 LDA #1020",
    "STA #3040",
    "ADD2 LDA #1004",
    "DATA1 BYTE C='ABC'",
    "DATA2 EQU 10",
    "END"
]


# ---------------- OPCODES ----------------

opcode = ["LDA", "STA", "JMP"]


# ---------------- VARIABLES ----------------

symbol_table = {}

start_address = 0

location_counter = 0

program_name = ""


# ---------------- PASS 1 ----------------

for line in program:

    words = line.split()

    # START
    if "START" in line:

        program_name = words[0]

        start_address = int(words[2], 16)

        location_counter = start_address

        continue

    # END
    if words[0] == "END":
        break

    label = ""

    # LABEL PRESENT
    if words[0] not in opcode and words[0] not in ["BYTE", "EQU"]:

        label = words[0]

        words = words[1:]

    mnemonic = words[0]

    operand = words[1] if len(words) > 1 else ""

    # STORE SYMBOL
    if label:

        if mnemonic == "EQU":

            symbol_table[label] = operand

        else:

            symbol_table[label] = hex(location_counter)[2:].upper()

    # LOCATION COUNTER UPDATE

    if mnemonic in opcode:

        location_counter += 3

    elif mnemonic == "BYTE":

        value = operand.split("'")[1]

        location_counter += len(value)


# ---------------- PROGRAM LENGTH ----------------

program_length = location_counter - start_address


# ---------------- H RECORD ----------------

header = "H^" + \
         program_name + "^" + \
         hex(start_address)[2:].zfill(6).upper() + "^" + \
         hex(program_length)[2:].zfill(6).upper()


# ---------------- E RECORD ----------------

end_record = "E^" + \
             hex(start_address)[2:].zfill(6).upper()


# ---------------- OUTPUT ----------------

print("\nH RECORD\n")

print(header)

print("\nE RECORD\n")

print(end_record)


# ---------------- SYMBOL TABLE ----------------

print("\nSYMBOL TABLE\n")

print("Symbol Name\tValue")

for symbol in symbol_table:

    print(symbol,
          "\t\t",
          symbol_table[symbol])
