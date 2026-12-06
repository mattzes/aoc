from aocd import get_data

puzzle:str = get_data(day=4, year=2026)
# puzzle:str = """rro??
# ?g
# ?g???
# ??r?????
# ??g?
# ??
# yy?v?o
# ???v
# b?g??
# ?y??v?or
# ????r?o
# ??
# ?????
# ?r??v?r"""

barcode: str = puzzle.replace("\n", "")

for i in range(1, len(barcode)):
    partioned_barcodes = []
    for n in range(0, len(barcode), i):
        partioned_barcodes.append(barcode[n:n + i])
    
    max_chars = 1
    for j in range(i):
        chars = set()
    
        for sequence in partioned_barcodes:
            if len(sequence) > j and sequence[j] != "?":
                chars.add(sequence[j])
    
        if len(chars) > max_chars:
            max_chars = len(chars)
            break
    
    if max_chars == 1:
        break
            
    
    
print(i)