
test_dict = {'the': 1, 'sun': 2, 'is': 3, 'something': 2, 'that': 4, 'shines': 2, 'bright': 1, 'during': 1, 'the': 2, 'day': 1}
  
print("The original dictionary : " +  str(test_dict))
  
K = 2
G = 1
F = 3
L = 4

les = 0
ges = 0
fes = 0 
res = 0
for key in test_dict:
    if test_dict[key] == K:
        res = res + 1
      
print("The number 2 is stored as K. Frequency of K is : " + str(res))

for key in test_dict:
    if test_dict[key] == G:
        les = les + 1

print("The number 1 is stored as G. Frequency of G is : " + str(les))

for key in test_dict:
    if test_dict[key] == F:
        fes = fes + 1

print("The number 3 is stored as F. Frequency of F is : " + str(fes))

for key in test_dict:
    if test_dict[key] == L:
        ges = ges + 1

print("The number 4 is stored as L. Frequency of L is : " + str(ges))