s={10,15,20.5,37.5,50,"string",True,"mauli"}

#Method of set 
s.add(60)
print("After adding 60:", s)

s.update({70.5,100})
print("After updating with {70.5,100}:", s)

s.update({"python"})
print("After updating with {'python'}:", s)

s.clear()
print("After clearing the set:", s)

s={10,15,20.5,37.5,50,"string",True,"mauli"}

s.copy()
print("After copying the set:", s)

s.remove(37.5)
print("After removing 37.5:", s)

s.discard(50)
print("After discarding 50:", s)

s.union()
print("After union with ():", s)

s.symmetric_difference({100,200})
print("After symmetric difference with {100,200}:", s)

s=(4,5,6,7,8,9,10)
s1=(1,2,4,7,8,30)

s.difference(s1)
print("After difference with s1:",s)

s.subset(s1)
print("After checking subset with s1:",s)   