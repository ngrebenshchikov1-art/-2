dryzia=int(input('сколько у буратино друзей?'))+1
konf=int(input('сколь конфет?'))
mkonf=set()
for i in range(1,dryzia):
    if int(konf/(i*dryzia))>=1:
        mkonf.add(int(konf/(i*dryzia)))
print(max(mkonf))