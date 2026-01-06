class player:
 def __init__(self):
    self.naem = ""
    self.symbol = ""

    def chose_naem(self):
        while True:
         naem = input("chose uor naem (only sempol): ")
         if naem.isalpha():
            self.naem = naem 
            break
         print("invalt naem . pleas use litars onle. ")

         def chose_symbol(self):
          while True:
             symbol = input("chose uor symbol (use onle sembol :)")
             if symbol.isalpha() and len(symbol) == 1:
               symbol.isalpha = symbol.upper 
               break


 class Menu:
    def display_main_menu(self):
        print("Welcome to XO game")
        print("Press S to start game")
        print("Press Q to quit game")

        while True:
            choice = input("Enter your choice (S or Q): ").upper()

            if choice in ["S", "Q"]:
                return choice
            else:
                print("Please choose S or Q only")

    def display_endgame_menu(self):
        menu_text = """
Game Over
1: Restart Game
2: Quit Game
"""

        while True:
            choice = input("Enter your choice (1 or 2): ")

            if choice in ["1", "2"]:
                return choice
            else:
                print("Please choose 1 or 2 only")
