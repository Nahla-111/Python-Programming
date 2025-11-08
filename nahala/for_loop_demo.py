#Fruits
fruits =[" Apple","Orange","Banana","Cherry "]
for fruit in fruits:
    print(fruit)

#letter
text = "N O P A R K I N G"
for letter in text:
    print(letter)

#Name
Names =[" Paul","Olivia","Alice "]
for Name in Names:
    print(Name)

#break_statments_in_for_loop
Names = [" Paul","Olivia","Alice "]
for Name in Names:
    if Name == "Alice":
        break
    print(Name)

#continue_statements_in_for_loop
fruits = [" Apple","Orange","Banana","Cherry "]
for fruit in fruits:
    if fruit == "Banana":
        continue
    print(fruit)
