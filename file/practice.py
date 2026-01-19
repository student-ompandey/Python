f = open("poem.txt")
content  = f.read()
if("twinkle" in content):
    print("yes twinkle is present")
else:
    print("no twinkle is not present")

f.close()