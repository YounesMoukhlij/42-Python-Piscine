ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}



# modify list
ft_list[1] = "World"

# modify tuple
temptuple = list(ft_tuple)
temptuple[1] = "Morocco"
newtuple = tuple(temptuple)
ft_tuple = newtuple

# modify set
ft_set.remove("tutu!")
ft_set.add("Khouribga")




# modify dict
ft_dict.update({"Hello" : "1337"})



print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
