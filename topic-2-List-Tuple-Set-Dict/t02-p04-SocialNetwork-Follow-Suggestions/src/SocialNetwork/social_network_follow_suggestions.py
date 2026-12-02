follows = {
    "asha": {"ravi","meena","kiran"}, #followers of asha
    "ravi": {"meena", "john"},   #followers of ravi
    "meena": {"john", "kiran","priya"},  #followers of meena
    "kiran": {"asha"}  #followers of kiran
}

user = "asha"  #need to find for ashs

suggestions = []  #storing the suggestions

for p1 in follows[user] :   #extracting followers from the user
    for p2 in follows[p1] :   #searching the non followers 
        if p2 not in follows[user] and p2 != user and p2 not in suggestions:  #three conditons if the user is not following, and user is not by itself, and user is not again in suggestions
            suggestions.append(p2)  #store the suggested user
    

print(suggestions)  #print the users