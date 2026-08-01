class Character:
    def __init__(self):
        self.zombie = {'hp': 175, 'damage': 15}
        self.player = {'hp': 100, 'damage': 15}
        self.keep = True

    def start(self):
        while self.keep:
            ask = input("\nWould you like to play a game where your goal is to beat a zombie? (yes/no): ").rstrip().lower()
            if ask == 'yes':
                self.keep = True
                self.zombie = {'hp': 175, 'damage': 15}
                self.player = {'hp': 100, 'damage': 15}
                self.tell_rules()
            elif ask == 'no':
                break
            else:
                print("\nPlease, enter only yes/no!")
                continue
        
    def tell_rules(self):
        while self.keep:
            print("\nYou have 100hp, while the zombie has 175.\nyour damage can be 24 if you pick the damage booster, but it commonly is 15.\nAfter each enemy's atack you commonly lose 15hp, but with defence booster enemy's next attack takes only 9hp instead of the common 15.\n\nEnter 'q' at any point of the game to quit!\nThe first move is yours, but remember that you attack in turns!")
            getting_sure = input("\n\nAre you sure you want to fight it? (start/ stop): ").rstrip().lower()
            if getting_sure == 'stop':
                break
            elif getting_sure == 'start':
                self.game()
            else:
                print("\nPlease, enter only start/ stop!")
        
    def game(self):
        while True:
            pick = input("\nPlease, pick a boost! you can pick damage/ defence: ").rstrip().lower()
            if pick == 'damage':
                self.damage_boost()
                self.check()
                if not self.keep:
                    break
            elif pick == 'defence':
                self.defence_boost()
                self.check()
                if not self.keep:
                    break  
            elif pick == 'q':
                self.keep = False
                break
            else:
                print("Please, enter damage/ defence or q to quit!")
                continue
    
    def damage_boost(self):
        self.player['damage'] = 22
        self.zombie['hp'] -= self.player['damage']
        print(f"\nYou hit the zombie and delivered {self.player['damage']} damage!\nNow his health is:\n----- {self.zombie['hp']}hp -----")
        if self.zombie['hp'] <= 0:
            self.player['damage'] = 15
            return
        
        print("\nNow it is the zombies turn to attack!")
        self.player['hp'] -= self.zombie['damage']
        print(f"The zombie hit you and delivered {self.zombie['damage']} damage!\nNow your health is:\n----- {self.player['hp']}hp -----")
        self.player['damage'] = 15

    def defence_boost(self):
        self.zombie['damage'] = 9
        self.zombie['hp'] -= self.player['damage']
        print(f"\nYou hit the zombie and delivered {self.player['damage']} damage!\nNow his health is:\n----- {self.zombie['hp']}hp -----")
        if self.zombie['hp'] <= 0:
            self.zombie['damage'] = 15
            return
        print("\nNow it is the zombies turn to attack!")
        self.player['hp'] -= self.zombie['damage']
        print(f"The zombie hit you and delivered {self.zombie['damage']} damage!\nNow your health is:\n----- {self.player['hp']}hp -----")
        self.zombie['damage'] = 15

    def check(self):
        
        if self.zombie['hp'] <= 0:
            print("\nCongratulations, you successfully beated the zombie!")
            self.keep = False
            return

        elif self.player['hp'] <= 0:
            print("\nI'm sorry, but you lost to the zombie.")
            self.keep = False
            return
                    
character = Character()
character.start()