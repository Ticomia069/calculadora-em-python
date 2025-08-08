import random

class Player:
    def __init__(self, name: str, is_computer: bool = False): # representa um humano ou um computador
        self.name = name  # nome do jogador
        self.computer = is_computer # se é um computador ou não
        self.score = 0
        self.valid_choices = ["rock", "paper", "scissors"] # escolhas validas

    def make_choice(self) -> str:
       ## se for um computador, escolhe aleatoriamente
        if self.computer:
            choice = random.choice(self.valid_choices)
            return choice
            ## se for um humano, pede para escolher
        while True:
            prompt = f"{self.name}, please choose rock, paper or scissors: "
            choice = input(prompt).lower() # pede para o jogador escolher

            if choice in self.valid_choices: # verifica se a escolha é valida
                return choice
            else:
                print("Invalid choice. Please try again.")

class Game:
    def __init__(self, player1: Player, player2: Player):
      self.player1 = player1
      self.player2 = player2
      self.winning_conditions = {
          "rock": "scissors",
          "paper": "rock",
          "scissors": "paper"
      }

    def winning_choice(self, choice1: str, choice2: str) -> Player | None:
        if choice1 == choice2:
            return None
            # verifica se a escolha 1 ganha da escolha 2
        if self.winning_conditions[choice1] == choice2:
            return self.player1
        else:
            return self.player2
            # verifica se a escolha 2 ganha da escolha 1
    def play_round(self) -> None:
        choice1 = self.player1.make_choice()
        choice2 = self.player2.make_choice()
        winner = self.winning_choice(choice1, choice2)

        display_translation = {"rock": "Rock", "paper": "Paper", "scissors": "Scissors"}

        print(f"\n-> {self.player1.name} played: {display_translation[choice1]}")
        print(f"-> {self.player2.name} played: {display_translation[choice2]}")
        if winner:
            print(f"-> {winner.name} wins this round!")
            winner.score += 1
        else:
            print("-> This round is a tie!")

    def view_scores(self) -> None:
        print("\n--- SCOREBOARD ---")
        print(f"{self.player1.name}: {self.player1.score}")
        print(f"{self.player2.name}: {self.player2.score}")
        print("-" * 18 + "\n")

    def play_game(self) -> None:
        while True:
            self.play_round()
            self.view_scores()
            play_again = input("Do you want to play again? (yes/no): ").lower()
            if play_again != "yes":
                break
            print("Thanks for playing!")

 #Entry point of the program: only runs when the file is executed directly.
if __name__ == "__main__":
    # Creates the players: one human and one computer.
    player_human = Player(name="You")
    player_computer = Player(name="Computer", is_computer=True)

    # Creates and starts the game.
    game_match = Game(player1=player_human, player2=player_computer)
    game_match.play_game()
  
