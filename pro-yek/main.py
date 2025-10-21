'''
Mani Ajorloo
'''
import random
from colorama import Fore, Style, init
init(autoreset=True)
rand = random.randint(1, 100)
print(rand)
max_attempts = 10   
attempts = 0        
score = 100


print(f' shoma {max_attempts} bar forsat darid \n ')

while attempts < max_attempts:
    user = input(Fore.WHITE + " beyn adade 1 ta 100 hans bezan :  ")
    
    if user == 'q':
        print(Fore.YELLOW + " 🚪 shoma az bazi kharej shodid. felan 🙌")
        break
    elif not user.isdigit():
        print(Fore.RED + " ❌ vorodi adad nist adad vared kon. ")
        continue
    
    user = int(user)
    if user > 100 or user < 1:
        print(Fore.YELLOW +" ⚠️  adad dorost vared konid : lotfan adadi beyn 1 ta 100 vared konid. ")
        continue
    
    attempts += 1 
    
    if user < rand:
        print(Fore.MAGENTA + " adad khoshike : adadi bozorg vared kon. ")
    elif user > rand:
        print(Fore.MAGENTA + " adad bozorge : adadi khochik vared kon. ")
    else:
        print(Fore.GREEN + "Afarin! tonsty adad dorost ro peyda kony.")
        print(Fore.GREEN +  f" inam emtiyazet :  {score} ")
        break
    
    
    if attempts == 3:
        if rand % 2 == 0:
            print(Fore.BLUE + f"adad mored nazar hast : even 🔵")
        else:
            print(Fore.BLUE + f"adad mored nazar hast : odd 🔴")
    
    
    score -= 10
    score = max(score, 0)
    print(Fore.CYAN + f" emtiaz shoma ta alan : {score}")
    print(f"Emtiyazet Alan : {score} | Talash haye mondat : {max_attempts - attempts}\n")

else:
    print(Fore.RED + f" forsat tamom shod ! adad dorost {rand} bod. ")









