from collections import deque
ciphertext=input("enter ciphertext").lower()
mem=deque("",maxlen=7)
found_coincidences=[]
try_coincidences=[]
letBetween=[]
s2=0
keylenval=[]
x=3
for n in range(16):
    keylenval.append([x, 0])
    x=x+1

for n in ciphertext:
    mem.append(n)
    if len(mem)>=4:
        if ciphertext.count(mem[0]+mem[1]+mem[2]+mem[3]) > 3:
            word=mem[0]+mem[1]+mem[2]+mem[3]
            number=ciphertext.count(word)
            found_coincidences.append((word,number,4))
    if len(mem)>=5:
        if ciphertext.count(mem[0]+mem[1]+mem[2]+mem[3]+mem[4]) > 3:
            word=mem[0]+mem[1]+mem[2]+mem[3]+mem[4]
            number=ciphertext.count(word)
            found_coincidences.append((word,number,5))
    if len(mem)>=6:
        if ciphertext.count(mem[0]+mem[1]+mem[2]+mem[3]+mem[4]+mem[5]) > 3:
            word=mem[0]+mem[1]+mem[2]+mem[3]+mem[4]+mem[5]
            number=ciphertext.count(word)
            found_coincidences.append((word,number,6))
    if len(mem)>=7:
        if ciphertext.count(mem[0]+mem[1]+mem[2]+mem[3]+mem[4]+mem[5]+mem[6]) > 3:
            word =mem[0]+mem[1]+mem[2]+mem[3]+mem[4]+mem[5]+mem[6]
            number = ciphertext.count(word)
            found_coincidences.append((word, number,7))
found_coincidences.sort(key=lambda x: (x[2], x[1]), reverse=True)
found_coincidences = list(dict.fromkeys(found_coincidences))
for v in found_coincidences:
    if v[2] == 7:
        try_coincidences.append(v)
        break
for v in found_coincidences:
    if v[2] == 6:
        try_coincidences.append(v)
        break
for v in found_coincidences:
    if v[2] == 5:
        try_coincidences.append(v)
        break
for v in found_coincidences:
    if v[2] == 4:
        try_coincidences.append(v)
        break
print(try_coincidences)
for n in range(try_coincidences[3][1]-1):
    s1=ciphertext.find(try_coincidences[3][0],s2)
    s2=ciphertext.find(try_coincidences[3][0],s1+1)
    letBetween.append((s2-s1-4))
print(letBetween)
for n in letBetween:
    prom=0
    for x in range(16):
        if n%(prom+3)==0:
            keylenval[prom][1]=keylenval[prom][1]+1
        prom=prom+1
keylenval.sort(key=lambda x: (x[1]), reverse=True)
print(keylenval)
if keylenval[0][1]!=keylenval[1][1]:
    print("Délka klíče je " + str(keylenval[0][0]))
else:
    print("Délka Klíče je pravděpodobně: " + str(keylenval[0][0]))