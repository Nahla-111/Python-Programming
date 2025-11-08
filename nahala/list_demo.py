#string list
my_list = ["apple", "banana", "cherry"]
print(my_list)

#number list
numbers = [1,2,3,4,5,6]
print(numbers)

#mixed list
mixed_list = [9,"apple" , 241, True]
print(mixed_list)

#empty list
empty_list = []
print(len(empty_list))

#accessing elements from list
fruits = ["apple","cherry","kiwi","peach"]

first_fruit = fruits[0]
print(first_fruit)
second_fruit = fruits[1]
print(second_fruit)
third_fruit = fruits[2]
print(third_fruit)
fourth_fruit_alt = fruits[-1]
print(fourth_fruit_alt)

#updating fruit list
fruits[0]= "peach"
print(fruits)
fruits[2]= "apple"
print(fruits)
fruits[1]= "cherry"
print(fruits)
fruits[3]= "kiwi"
print(fruits)

#append method
fruits = []
fruits.append("banana")
fruits.append("apple")
fruits.append("cherry")
print(fruits)

#insert method
fruits.insert(1,"peach")
print(fruits)

#extend method
fruits.extend(["kiwi","orange"])
print(fruits)

#reverse method
fruits.reverse()
print(fruits)  