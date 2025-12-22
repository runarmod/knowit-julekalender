lines = open("input.txt").read().strip().splitlines()

sum_linje_score = 0
sum_ascii_krampus = 0

for line_nr, line in enumerate(lines, start=1):
    for c in line:
        if c in "Md+":
            sum_linje_score += line_nr
        else:
            sum_ascii_krampus += ord(c)

print(sum_linje_score - sum_ascii_krampus)
