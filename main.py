from menu_orangeM import menu_orange
print("=========================================")
print("Composez #144#")
print("=========================================")
print()
while True:
    ussd_Om=input("donner le code de consultation du menu orange money: ")
    if ussd_Om == "#144#":
        
        menu_orange()
    else:
        print("invalide")