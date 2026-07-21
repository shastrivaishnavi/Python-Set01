# Find the first Character that appears Only One 

# I/P - text = "programming"
# O/P - p

text = "programming"

for ch in text:
    if text.count(ch) == 1:
        print(ch)
        break

