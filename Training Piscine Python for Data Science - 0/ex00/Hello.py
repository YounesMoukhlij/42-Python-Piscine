ft_list = ["Hello"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}
ft_list.append("World!")
new_ft_tuple = list(ft_tuple)
new_ft_tuple[1] = "France!"
ft_tuple = new_ft_tuple
ft_set.remove("tutu!")
ft_set.add("Paris!")
ft_dict.update({"Hello": "42Paris!"})
print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
