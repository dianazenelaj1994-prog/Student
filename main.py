# Përgjigjet e sakta
pergjigjet_e_sakta = ["B","D","A","A","C","A","B","A","C","B",
                      "C","C","C","D","B","A","D","D","D","A"]

with open("student.txt", "r") as f:
    pergjigjet_studentit = [rresht.strip().split()[-1] for rresht in f.readlines()]

te_sakta = 0
pyetjet_gabim = []

for i in range(20):
    if pergjigjet_studentit[i] == pergjigjet_e_sakta[i]:
        te_sakta += 1
    else:
        pyetjet_gabim.append(i+1)

if te_sakta >= 15:
    rezultati = "Studenti ka kaluar provimin."
else:
    rezultati = "Studenti ka dështuar provimin."

print(rezultati)
print("Përgjigje të sakta:", te_sakta)
print("Përgjigje të gabuara:", 20 - te_sakta)
print("Pyetjet e gabuara:", pyetjet_gabim)

with open("raport.txt", "w") as f:
    f.write(rezultati + "\n")
    f.write("Përgjigje të sakta: " + str(te_sakta) + "\n")
    f.write("Përgjigje të gabuara: " + str(20 - te_sakta) + "\n")
    f.write("Pyetjet e gabuara: " + str(pyetjet_gabim) + "\n")