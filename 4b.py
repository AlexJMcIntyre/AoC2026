file = open("4.txt")
lines = file.readlines()



def barcodecheck(barcode, seg_length):
    segs = []
    for i in range(seg_length):
        #every ith character:
        ith = []
        for c in range(i,len(barcode),seg_length):
            #print(barcode[c])
            if barcode[c]!='?' and barcode[c] not in ith:
                ith.append(barcode[c])
        #print(len(ith), ith)
        if len(ith) > 1:
            return False
    return True

ans =[]
b = ''
for barcode in lines:
    b += barcode.strip()


for l in range (1, len(b), 1):
    print(l)
    if barcodecheck(b,l):
        ans.append(l)
        break
print(ans)
print(sum(ans))
