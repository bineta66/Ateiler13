import sys
solde=50000000
def menu_orange():
    while True:
        print("====================Menu Orange Money=====================")
        print("1: consulter le solde")
        print("2:Acheter du credit")
        print("3:Effectuer un transfert")
        print("4:Quitter")
        print("=========================================")

        option=input("entre une option: ")
        if option == "1":
            consultation_solde()

        elif option == "2":
            acheter_credit()

        elif option == "3":
            transfert()

        elif option == "4":
            print("fin du programme")
            sys.exit()
        else:
            print("option invalide")

# fonction consulter
def consultation_solde():
    global solde
    code()
    print(" le solde de votre compte est :" ,solde,"FCFA")
    while True:
            print("---")
            print("9:Acceuil")
            print("0:voir les details")
            print("1:Quitter")
            
            choix=input("donner votre choix")
            if choix == "9":
                bb=input("tapes entrer pour continuer")
                menu_orange()   
            if choix == "0":
                voirDetails()
            elif choix == "1":
                print("Au revoir")
                sys.exit()
            else:
                print("invalide")
        
# fonction Acheter credit

def  acheter_credit():
    while True:
        print("=========================================")
        print("je souhaite d'acheter credit ") 
        print("1: sur mon numero")
        print("2: sur un autre numero orange ou kirene")
        print("3:un numero promobile")
        print("--------")
        print("9:Acceuil")
        print("0:Quitter")
        print("=========================================")

        choix=input("entre votre choix")
        if choix == "1":
            monNumero()
        elif choix == "2":
            autreNumero()
        elif choix == "3":
            Promobile()
        elif choix == "9":
            bb=input("tapes entrer pour continuer")
            menu_orange()
        elif choix == "0":
            print("Au revoir")
            sys.exit()   
        else:
            print("invalide")
                      
# fonction transfert 
def  transfert():
      while True:
        print("=========================================")
        print("1:transfert Nationale") 
        print("2:transfert international")
        print("3:reception intermationale")
        print("4:utliser mon code de transfert RIA")
        print("5:Annuler un transfert vers un compte OM")
        print("6:NUmeros favoris transfert")
        print("9:Acceuil")
        print("0:Quitter")
        print("=========================================")

        choix=input("entre votre choix :  ")
        if choix == "1":
            transfert_N()
        elif choix == "2":
            transfert_T()
        elif choix == "3":
            reception()
        elif choix == "4":
            code_Ria()
        elif choix == "5":
            annuler()
        elif choix == "6":
            favoris() 
        elif choix == "9":
            bb=input("tapes entrer pour continuer")
            menu_orange()       
        elif choix == "0":
            print("Au revoir")
            sys.exit()   
        else:
            print("invalide")




def voirDetails():
    print("=========================================") 
    print("")
    while True:
         print("9:Acceuil")
         print("1:Quitter")
         print("0:prec")
         

         choix=input("votre choix: ")
         if choix == "9":
                bb=input("tapes entrer pour continuer")
                menu_orange() 
         elif choix == "0":
               consultation_solde()         
         
         elif choix == "1":
                print("Au revoir")
                sys.exit()
         else:
                print("invalide")

def monNumero():
      while True:
            print("=========================================")
            print("3:je souhaite acheter sur mon numero")
            print("9: Acceuil")
            print("0:prec")
            print("1:Quitter")
            print("=========================================")

            choix=input("votre choix: ")

            if choix == "9":
                    bb=input("tapes entrer pour continuer")
                    menu_orange() 
            elif choix == "3":
                   TelephoneN()
            elif choix == "0":
                    acheter_credit()         
                
            elif choix == "1":
                        print("Au revoir")
                        sys.exit()
            else:
                        print("invalide")

def autreNumero():
        while True:
            print("=========================================")
            print("je souhaite acheter sur un autre numero")
            print("9: Acceuil")
            print("0:prec")
            print("1:Quitter")
            print("=========================================")

            choix=input("votre choix: ")
            if choix == "9":
                    bb=input("tapes entrer pour continuer")
                    menu_orange() 
            elif choix == "0":
                    acheter_credit()          
                
            elif choix == "1":
                        print("Au revoir")
                        sys.exit()
            else:
                        print("invalide")

def  Promobile():
        while True:
            print("=========================================")
            print("je souhaite acheter sur un Promobile")
            print("9: Acceuil")
            print("0:prec")
            print("1:Quitter")
            print("=========================================")
            choix=input("votre choix: ")
            if choix == "9":
                    bb=input("tapes entrer pour continuer")
                    menu_orange() 
            elif choix == "0":
                     acheter_credit()          
                
            elif choix == "1":
                        print("Au revoir")
                        sys.exit()
            else:
                        print("invalide") 

def transfert_N():
      while True:
            print("=========================================")
            print("3:je souhaite un transfert national")
            print("9: Acceuil")
            print("0:prec")
            print("1:Quitter")
            print("=========================================")

            choix=input("votre choix: ")
            if choix == "9":
                    bb=input("tapes entrer pour continuer")
                    menu_orange() 
            elif choix == "3":
                  Telephone_trans()        
            elif choix == "0":
                     transfert()         
                
            elif choix == "1":
                        print("Au revoir")
                        sys.exit()
            else:
                        print("invalide")

def transfert_T():
         while True:
            print("=========================================")
            print("je souhaite un transfert national")
            print("9: Acceuil")
            print("0:prec")
            print("1:Quitter")
            print("=========================================")

            choix=input("votre choix: ")
            if choix == "9":
                    bb=input("tapes entrer pour continuer")
                    menu_orange() 
            elif choix == "0":
                     transfert()         
                
            elif choix == "1":
                        print("Au revoir")
                        sys.exit()
            else:
                        print("invalide")

def reception():
           while True:
            print("=========================================")
            print("Reception")
            print("9: Acceuil")
            print("0:prec")
            print("1:Quitter")
            print("=========================================")

            choix=input("votre choix: ")
            if choix == "9":
                    bb=input("tapes entrer pour continuer")
                    menu_orange() 
            elif choix == "0":
                     transfert()         
                
            elif choix == "1":
                        print("Au revoir")
                        sys.exit()
            else:
                        print("invalide")

def code_Ria():
         while True:
            print("=========================================")
            print("code Ria")
            print("9: Acceuil")
            print("0:prec")
            print("1:Quitter")
            print("=========================================")

            choix=input("votre choix: ")
            if choix == "9":
                    bb=input("tapes entrer pour continuer")
                    menu_orange() 
            elif choix == "0":
                     transfert()         
                
            elif choix == "1":
                        print("Au revoir")
                        sys.exit()
            else:
                        print("invalide") 

def annuler():
        while True:
            print("=========================================")
            print("je souhaite annuler une transfert")
            print("9: Acceuil")
            print("0:prec")
            print("1:Quitter")
            print("=========================================")

            choix=input("votre choix: ")
            if choix == "9":
                    bb=input("tapes entrer pour continuer")
                    menu_orange() 
            elif choix == "0":
                     transfert()         
                
            elif choix == "1":
                        print("Au revoir")
                        sys.exit()
            else:
                        print("invalide")  
                        
def   favoris():
        while True:
            print("=========================================")
            print(" les numero favoris pour  transfert")
            print("9: Acceuil")
            print("0:prec")
            print("1:Quitter")
            print("=========================================")

            choix=input("votre choix: ")
            if choix == "9":
                    bb=input("tapes entrer pour continuer")
                    menu_orange() 
            elif choix == "0":
                     transfert()         
                
            elif choix == "1":
                        print("Au revoir")
                        sys.exit()
            else:
                        print("invalide")  
def TelephoneN():
        
       while True:
              Telephone=input("donner ton numero")
              if len(Telephone) == 9 and Telephone[:2] in ["77","78","75"]  :
                     if Telephone.isdigit():
                            saisie_montant()
                     else:
                            print("il doit etre des chifress") 
              else:
                     print("le numero doit etre des 9 chiffres , est commencer par 77,78,75")
  
def saisie_montant():
    global solde   

    while True:
        montant = input("Donner le montant : ")
      

        if not montant.isdigit():
            transaction_invalid1()

        montant = int(montant)

        if montant <= 0:
           transaction_invalid1()
        code() 
        if montant > solde:
            print("Solde insuffisant")
            sys.exit()

        
        solde_nouveau = solde - montant
        solde=solde_nouveau
        print("Vous avez effectué un transfert de :", montant)
        print("Nouveau solde :", solde_nouveau)
        bb = input("Tapez Entrée pour continuer")
        menu_orange()



def montant_transfert():
    global solde

    while True:
        montant = input("Donner le montant : ")
        

        if not montant.isdigit():
            transaction_invalid1()
            

        montant = int(montant)

        if montant <= 0:
            transaction_invalid1()

        if montant > solde:
            print("Solde insuffisant")
            sys.exit()
        code()
        solde_nouveau = solde- montant
        solde=solde_nouveau
        print("Vous avez effectué un transfert de :", montant)
        print("Nouveau solde :", solde_nouveau)
        bb = input("Tapez Entrée pour continuer")
        menu_orange()

def Telephone_trans():
        
       while True:
              Telephone=input("donner ton numero")
              if len(Telephone) == 9 and Telephone[:2] in ["77","78","75"]  :
                     if Telephone.isdigit():
                            montant_transfert()
                     else:
                            print("il doit etre des chifress") 
              else:
                     print("le numero doit etre des 9 chiffres , est commencer par 77,78,75")
def code():
    mot_passe_correcte = "1797"
    mot_passe = input("Donner un mot de passe : ")
    tentative = 1

    while tentative < 3 and mot_passe != mot_passe_correcte:
        print("Mot de passe incorrect, réessayez.")
        mot_passe = input("Donner un mot de passe : ")
        tentative += 1

    if mot_passe == mot_passe_correcte:
        return   
    else:
        print("Compte bloqué")
        sys.exit()

def transaction_invalid1():
         while True:
            print("=========================================")
            print(" les numero favoris pour  transfert")
            print("9: Acceuil")
            print("0:prec")
            print("=========================================")

            choix=input("votre choix: ")
            if choix == "9":
                    bb=input("tapes entrer pour continuer")
                    menu_orange() 
            elif choix == "0":
                     transfert()         
                
        
            else:
                        print("invalide")  

                 
