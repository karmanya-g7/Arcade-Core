from core.game_base import Game
import pygame
import numpy as np

DARK_SQ=(74,46,18)
LIGHT_SQ=(235,205,162)
BOARD_BDR=(48,28,8)
P1_COLOR=(185,30,30)
P1_RIM=(230,90,90)
P2_COLOR=(18,18,18)
P2_RIM=(80,80,80)
KING_GOLD=(255,215,0)
KING_DARK=(180,140,0)
SEL_RING=(255,230,0)
CAN_RING=(255,200,50)
DOT_COLOR=(200,200,200)
SHADOW=(0,0,0)

WIDTH, HEIGHT = 1024, 800

class Checkers(Game):
    def __init__(self,p1,p2):
        super().__init__(p1,p2,8,8)
        self.cell_size=80
        board_width = self.columns * self.cell_size
        board_height = self.rows * self.cell_size

        self.offset_x = (WIDTH - board_width) // 2
        self.offset_y = (HEIGHT - board_height) // 2

        self.selected=None
        self.valid_moves={}
        self.must_capture=False
        self.init_board()

    def init_board(self):
        for r in range(8):
            for c in range(8):
                if (r+c)%2==1:
                    if r<3:
                        self.board[r][c]=-1 # player 2 pieces
                    elif r>4:
                        self.board[r][c]=1  # player 1 pieces

    def get_directions(self,piece):
        # Normal pieces move forward only, kings move both ways
        if piece==1: return [(-1,-1),(-1,1)]
        if piece==-1: return [(1,-1),(1,1)]
        return [(-1,-1),(-1,1),(1,-1),(1,1)]

    def get_all_moves(self,player):
        captures,normal={},{}
        for r in range(8):
            for c in range(8):
                piece=self.board[r][c]
                if piece==0: continue
                if player==1 and piece<0: continue
                if player==2 and piece>0: continue
                moves,caps=self.get_moves_for_piece(r,c)
                if caps: captures[(r,c)]=caps
                elif moves: normal[(r,c)]=moves
        
        # If capture exists: must play capture (rule)
        return (captures,True) if captures else (normal,False)

    def get_moves_for_piece(self,r,c):
        piece=self.board[r][c]
        dirs=self.get_directions(piece)
        moves,captures=[],[]

        for dr,dc in dirs:
            nr,nc=r+dr,c+dc
            if 0<=nr<8 and 0<=nc<8:
                target=self.board[nr][nc]

                if target==0:
                    # Simple move
                    moves.append((nr,nc))
                elif target*piece<0:
                    # Enemy piece: check for capture
                    jr,jc=nr+dr,nc+dc
                    if 0<=jr<8 and 0<=jc<8 and self.board[jr][jc]==0:
                        captures.append((jr,jc,nr,nc))
        return moves,captures

    def make_move(self,move):
        sr,sc=self.selected
        piece=self.board[sr][sc]

        if self.must_capture:
            for m in self.valid_moves.get((sr,sc),[]):
                if (move[0],move[1])==(m[0],m[1]):
                    # Capture
                    self.board[move[0]][move[1]]=piece
                    self.board[sr][sc]=0
                    self.board[m[2]][m[3]]=0

                    r,c=move
                    if piece==1 and r==0:
                        # Promote to king
                        self.board[r][c]=2
                        self.selected=None
                        self.valid_moves={}
                        return True
                    if piece==-1 and r==7:
                        self.board[r][c]=-2
                        self.selected=None
                        self.valid_moves={}
                        return True
                    
                    # Check for multi-jump
                    self.selected=(move[0],move[1])
                    _,new_caps=self.get_moves_for_piece(*self.selected)
                    if new_caps:
                        self.valid_moves={self.selected:new_caps}
                        self.must_capture=True
                        return False
                    break
        else:
            # Normal move
            self.board[move[0]][move[1]]=piece
            self.board[sr][sc]=0
            r,c=move
            if piece==1 and r==0:
                self.board[r][c]=2
            elif piece==-1 and r==7:
                self.board[r][c]=-2

        self.selected=None
        self.valid_moves={}
        return True

    def check_winner(self):
        has_p1=np.any(self.board>0)
        has_p2=np.any(self.board<0)
        if not has_p1:
            self.winner=self.p2
            return True
        if not has_p2:
            self.winner=self.p1
            return True
        moves,_=self.get_all_moves(self.get_player_id())
        if not moves:
            self.winner=self.p2 if self.current==self.p1 else self.p1
            return True
        return False

    def check_draw(self):
        return False

    def draw(self,screen):
        board_rect = pygame.Rect(
            self.offset_x,
            self.offset_y,
            self.columns * self.cell_size,
            self.rows * self.cell_size
        )

        pygame.draw.rect(screen, BOARD_BDR, board_rect)
        pygame.draw.rect(screen, (255,255,255), board_rect, 2)

        player=self.get_player_id()
        all_moves,_=self.get_all_moves(player)

        for r in range(8):
            for c in range(8):
                rect=pygame.Rect(
                    self.offset_x+c*self.cell_size,
                    self.offset_y+r*self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                sq_color=LIGHT_SQ if (r+c)%2==0 else DARK_SQ
                pygame.draw.rect(screen,sq_color,rect)

                if (r,c)==self.selected:
                    pygame.draw.rect(screen,SEL_RING,rect,4)

                piece=self.board[r][c]
                if piece!=0:
                    cx,cy=rect.center
                    p_color=P1_COLOR if piece>0 else P2_COLOR
                    rim=P1_RIM if piece>0 else P2_RIM

                    pygame.draw.circle(screen,SHADOW,(cx+3,cy+3),28)
                    pygame.draw.circle(screen,p_color,(cx,cy),28)
                    pygame.draw.circle(screen,rim,(cx,cy),28,3)

                    if self.selected is None and (r,c) in all_moves:
                        pygame.draw.circle(screen,CAN_RING,(cx,cy),28,3)

                    if abs(piece)==2:
                        pygame.draw.circle(screen,KING_GOLD,(cx,cy),12)
                        pygame.draw.circle(screen,KING_DARK,(cx,cy),12,2)

        dest_moves=self.valid_moves.get(self.selected,[]) if self.selected else []
        for m in dest_moves:
            mr,mc=m[0],m[1]
            dot_rect=pygame.Rect(
                self.offset_x+mc*self.cell_size,
                self.offset_y+mr*self.cell_size,
                self.cell_size,
                self.cell_size,
            )
            pygame.draw.circle(screen,DOT_COLOR,dot_rect.center,12)

        font=pygame.font.Font(None,36)
        label=f"{self.current}'s Turn"
        screen.blit(font.render(label,True,(255,255,255)),(310,15))
    
        if self.game_over:
            font = pygame.font.Font(None, 50)

            if self.winner == "-":
                text = "Draw"
            else:
                text = f"Winner: {self.winner}"

            text_surface = font.render(text, True, (255, 255, 0))
            text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT - 40))
            screen.blit(text_surface, text_rect)

    def handle_event(self,event):
        if event["type"]!="CLICK":
            return

        x,y=event["pos"]
        c=(x-self.offset_x)//self.cell_size
        r=(y-self.offset_y)//self.cell_size
        if not (0<=r<8 and 0<=c<8):
            return

        if self.selected and self.must_capture and self.selected in self.valid_moves:
            caps=self.valid_moves[self.selected]
            if any((r,c)==(m[0],m[1]) for m in caps):
                finished=self.make_move((r,c))
                if finished:
                    if self.check_winner():
                        self.game_over=True
                    else:
                        self.switch_turn()
            return

        player=self.get_player_id()
        moves,must_cap=self.get_all_moves(player)
        self.must_capture=must_cap

        if self.selected:
            sel_moves=moves.get(self.selected,[])
            if any((r,c)==(m[0],m[1]) for m in sel_moves):
                self.valid_moves=moves
                finished=self.make_move((r,c))
                if finished:
                    if self.check_winner():
                        self.game_over=True
                    else:
                        self.switch_turn()
            elif (r,c) in moves:
                self.selected=(r,c)
                self.valid_moves=moves
            else:
                self.selected=None
                self.valid_moves={}
        elif (r,c) in moves:
            self.selected=(r,c)
            self.valid_moves=moves