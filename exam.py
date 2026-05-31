text=open("sample.txt").read().lower()
word=text.split()

freq={}

for w in word:
    freq[w]=freq.get(w,0)+1
top10=sorted(freq.items(),key = lambda x:x[1], reverse=True)[:10]
for word,count in top10:
    print(word,":",counr)
