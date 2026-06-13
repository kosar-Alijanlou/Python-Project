#Duplicate Names in Two Lists

names1 = ["ahmad", "mohsen", "zahra", "goli", "ali"]
names2 = ["zahra", "setin", "aria", "ahmad", "neda"]
duplicate_names = []

for dup_name1 in names1:
    for dup_name2 in names2:
        if dup_name1 == dup_name2:
            duplicate_names.append(dup_name1)

print(duplicate_names)