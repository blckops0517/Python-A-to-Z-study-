# Loop dictionary

ddict={"mango":"yellow","apple":"red",}

for x in ddict.keys():
    print(x)

for x in ddict.values():
    print(x)

# Copy dictionary

my=ddict.copy()
my=dict(ddict)

#Nested dictionary


myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }}

print(myfamily)
print("")

print(myfamily["child2"]["name"])
