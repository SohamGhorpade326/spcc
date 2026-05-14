##

Variables
blocks Dictionary
blocks = {}

Stores:

block_name → block_length

Example:

CODE → 6
DATA → 6
Current Block
current_block = "DEFAULT"

Tracks:

Active program block
Start Address
start_address = 0x1000

Program starts at:

1000 hex
5. Main Loop
for line in program:

Reads program line by line.

6. START Directive
if words[0] == "START":

Gets:

1000

and stores start address.

7. USE Directive
elif words[0] == "USE":

Changes current block.

Example:

USE DATA

means:

Now instructions belong to DATA block
8. Create Block Entry
if current_block not in blocks:

If block appears first time:
create entry.

9. RESW Directive
if words[0] == "RESW":

Example:

RESW 2

Means:

Reserve 2 words

1 word = 3 bytes.

So:

2 × 3 = 6 bytes
10. Normal Instructions
else:
    blocks[current_block] += 3

Every SIC instruction size:

3 bytes
11. TRACE PROGRAM STEP-BY-STEP
Line 1
START 1000

Start address:

1000
Line 2
USE CODE

Current block:

CODE

Create:

CODE → 0
Line 3
LDA ALPHA

Instruction:

+3 bytes

CODE block:

3
Line 4
STA BETA

Again:

+3

CODE:

6
Line 5
USE DATA

Switch block:

DATA
Line 6
RESW 2

Reserve:

2 × 3 = 6 bytes

DATA:

6
Line 7
USE EXTRA

Switch block:

EXTRA
Line 8
LDA GAMMA

Instruction:

+3 bytes

EXTRA:

3
FINAL BLOCK SIZES
Block	Length
CODE	6
DATA	6
EXTRA	3

# SIC Program Blocks

program = [

    "START 1000",

    "USE CODE",
    "LDA ALPHA",
    "STA BETA",

    "USE DATA",
    "RESW 2",

    "USE EXTRA",
    "LDA GAMMA",

    "END"
]


# ---------------- VARIABLES ----------------

blocks = {}

current_block = "DEFAULT"

start_address = 0x1000


# ---------------- PROCESS ----------------

for line in program:

    words = line.split()

    # START
    if words[0] == "START":

        start_address = int(words[1], 16)

    # USE
    elif words[0] == "USE":

        current_block = words[1]

        if current_block not in blocks:
            blocks[current_block] = 0

    # END
    elif words[0] == "END":
        break

    else:

        if current_block not in blocks:
            blocks[current_block] = 0

        # RESW
        if words[0] == "RESW":

            blocks[current_block] += int(words[1]) * 3

        else:
            blocks[current_block] += 3


# ---------------- OUTPUT ----------------

print("\nPROGRAM BLOCK TABLE\n")

print("Block\tStart Address\tLength")

address = start_address

for block in blocks:

    print(block,
          "\t",
          hex(address)[2:].upper(),
          "\t\t",
          blocks[block])

    address += blocks[block]
