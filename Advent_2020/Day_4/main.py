def solve_part_1():
    pass

def solve_part_2():
    pass

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    kw = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid", "cid"}
    # kw.sort()
    fields = set()
    cnt = 0
    for line in lines:
        if line == "\n":
            # fields.sort()
            # if fields == kw:
            #     cnt += 1
            if fields == kw or (fields == kw - {"cid"}):
                cnt += 1
            fields = set()
        tokens = line.split()
        for tok in tokens:
            key = tok.split(":")[0]
            val = tok.split(":")[1]
            fields.add(key)
            if key == "byr" and not (1920 <= int(val) <= 2002):
                fields.remove(key)
            elif key == "iyr" and not (2010 <= int(val) <= 2020):
                fields.remove(key)
            elif key == "eyr" and not (2020 <= int(val) <= 2030):
                fields.remove(key)
            elif key == "hgt":
                if val.endswith("cm"):
                    hgt_val = int(val[:-2])
                    if not (150 <= hgt_val <= 193):
                        fields.remove(key)
                elif val.endswith("in"):
                    hgt_val = int(val[:-2])
                    if not (59 <= hgt_val <= 76):
                        fields.remove(key)
                else:
                    fields.remove(key)
            elif key == "hcl":
                if not (val.startswith("#") and len(val) == 7 and all(c in "0123456789abcdef" for c in val[1:])):
                    fields.remove(key)
            elif key == "ecl":
                if val not in {"amb", "blu", "brn", "gry", "grn", "hzl", "oth"}:
                    fields.remove(key)
            elif key == "pid":
                if not (len(val) == 9 and val.isdigit()):
                    fields.remove(key)
            
        
    print(f"Part 1: {cnt}")