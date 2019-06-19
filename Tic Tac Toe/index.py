
#Tic Tac Toe

class Board:
    
    #Constructor initialization function 
    def __init__(self):
        
        #Class internal variable. Public to code.
        self.winner = "-"
        self.whose_turn = "X"
        self.board = [["-", "-", "-"],
                      ["-", "-", "-"],
                      ["-", "-", "-"]]
        
    def printb(self):
        for row in self.board:
            print(row)
            
        print("\n")

    def check_for_winner(self):
        self.winner = "-"
                
        #Horizontal check
        for row in self.board:
            if len(set(row)) == 1 and row[0] != "-":
                self.winner = row[0]
                return self.winner
            
        #Vertical check
        for column in range(3):
            verts = []
            for row in self.board:
                verts.append(row[column])
                
            if len(set(verts)) == 1 and verts[0] != "-":
                self.winner = verts[0]
                return self.winner
            
        #Diaganol check
        front_hoz = set([self.board[0][0],
                         self.board[1][1],
                         self.board[2][2],
                         ])
        
        back_hoz = set([self.board[0][2],
                        self.board[1][1],
                        self.board[2][0],
                        ])
        
        if len(front_hoz) == 1 and self.board[0][0] != "-":
            self.winner = self.board[0][0]
            return self.winner
            
        if len(back_hoz) == 1 and self.board[0][2] != "-":
            self.winner = self.board[0][2]
            return self.winner
            
        return self.winner
    
    def move(self, user_move):

        new_user_move = [int(coord) for coord in user_move]
      
        while self.board[new_user_move[0]][new_user_move[1]] != "-":
            new_user_move = input("Move (row, column): ").split(",")

        self.board[new_user_move[0]][new_user_move[1]] = self.whose_turn
        
        if self.whose_turn == "X":
            self.whose_turn = "O"
        else:
            self.whose_turn = "X"

        result = self.check_for_winner()
        
        if result != "-":
            print("\nWINNER IS " + result)
            self.printb()

b = Board()

while b.winner == "-":
    b.printb()
    user_turn = input("Move (row, column): ").split(",")
    b.move(user_turn)
