list_players = ["Маша", "Петя", "Саша", "Оля", "Кирилл", "Коля"]

delim= len(list_players) // 2 #делим игроков поровну

komanda1= list_players[:delim] #закидываем первую половину в 1 команду

komanda2 = list_players[delim:] #закидываем первую половину в 2 команду

print(komanda1)

print(komanda2)
