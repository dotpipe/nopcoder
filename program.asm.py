PROGRAM = [
    "LOAD R0 word",
    "IN_INDEX R1 R0",
    "LEN R2 R0",
    "BLACKLIST R3 R0",

    "AND R4 R1 R3",
    "OR R4 R4 R2",

    "FETCH R5 R0"
]
