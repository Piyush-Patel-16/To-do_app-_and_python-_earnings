user_prompt = input("Enter new member:") 
member = user_prompt + "\n"
f = open("members.txt","a")
f.write(member)
f.close()
