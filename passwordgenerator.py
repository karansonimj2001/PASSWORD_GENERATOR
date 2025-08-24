import random
import array
maxlen=10
a="1","2","3","4","5","6","7","8","9","0"
b='a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','w','x','y','z'
c='A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
cmbind=a+b+c
a1=random.choice(a)
b1=random.choice(b)
c1=random.choice(c)
d=a1+b1+c1
for x in range(maxlen - 2):
	d=d+random.choice(cmbind)
	d1=array.array('u',d)
	random.shuffle(d1)
	password=""
	for x in d1:
		password=password+x
print("this is a genrated password: " + password)