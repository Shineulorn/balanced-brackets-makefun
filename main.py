import os

name = os.listdir("/input")[0]
with open("/input/" + name, encoding="utf-8") as f:
    text = f.read()
# LF alone ends a line; the trailing LF leaves one empty piece to drop.
lines = text.split("\n")
lines.pop()
pairs = {")": "(", "]": "[", "}": "{"}
answers = []
for line in lines:
    stack = []
    ok = True
    for ch in line:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                ok = False
                break
    answers.append("true" if ok and not stack else "false")  # empty is balanced
with open("/output/" + name[:-3] + ".out", "w", encoding="utf-8") as f:
    f.write("\n".join(answers) + "\n")
