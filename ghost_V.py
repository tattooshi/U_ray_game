            elif dist1 <= 20:
                self.hitt1_x, self.hitt1_y = self.ghost1_x, self.ghost1_y    # ヒット 幽霊1の座標
                self.ghost1_x, self.ghost1_y = 300, 300
                self.score += 30
                self.hit_1_time = self.time  ###########
            elif dist7 <= 20:
                self.hitt7_x, self.hitt7_y = self.sunax, self.sunay    # ヒット 砂時計の座標
                self.sunax, self.sunay = 300, 300
                self.hit_7_time = self.time  ###########
            elif dist6 <= 20:                                         # ヒット 透明人間の座標                    
                self.hitt6_x, self.hitt6_y = self.ghost6_x, self.ghost6_y
                self.ghost6_x, self.ghost6_y = 300, 300
                self.score += 100
                self.hit_6_time = self.time  ###########
            elif dist8 <= 20:                                         # ヒット 眼鏡人魂の座標                    
                self.colk = 0
                self.hit_8_time = self.time  ###########
            else:
                self.score -= 5
                

        #===================================================================================#
        # ヒットされた幽霊が消えるまでの時間設定
        if self.time - 10 >= self.hit_1_time:
                self.hitt1_x, self.hitt1_y = 300, 300    # ヒット幽霊1  ###########
        if self.time - 10 >= self.hit_2_time:
                self.hitt2_x, self.hitt2_y = 300, 300    # ヒット幽霊2  ##########
        if self.time - 10 >= self.hit_3_time:
                self.hitt3_x, self.hitt3_y = 300, 300    # ヒット幽霊3  ##########
        if self.time - 10 >= self.hit_4_time:
                self.hitt4_x, self.hitt4_y = 300, 300    # ヒット幽霊4  ##########
        if self.time - 10 >= self.hit_5_time:
                self.hitt5_x, self.hitt5_y = 300, 300    # ヒット死神 
        if self.time - 20 >= self.hit_6_time:
                self.hitt6_x, self.hitt6_y = 300, 300    # ヒット透明人間 
        if self.time - 40 >= self.hit_7_time:
                self.hitt7_x, self.hitt7_y = 300, 300    # ヒット砂時計 
        if self.time - 100 >= self.hit_8_time:
                self.colk = 7   # ヒット眼鏡人魂の有効時間
        #===================================================================================#
        
        
        
        # 人魂1の動くスピード
        if self.bx >= 193:
            self.vx *= -1
        
        if self.bx <= 7:
            self.vx *= -1
        
        if self.by >= 190:
            self.vy *= -1
        
        if self.by <= 10:
            self.vy *= -1
        
        self.bx += self.vx
        self.by += self.vy
        
        # 人魂2の動くスピード
        if self.cx >= 193:
            self.wx *= -1
        
        if self.cx <= 7:
            self.wx *= -1
        
        if self.cy >= 190:
            self.wy *= -1
        
        if self.cy <= 10:
            self.wy *= -1
        
        self.cx += self.wx
        self.cy += self.wy
                            
                        
    def draw(self):
                
        # pyxel edit chiko_game.pyxres        
        # 画面の色
        pyxel.cls(0)           
        pyxel.blt(-3,105,0,48,152,203,90,0)
        pyxel.blt(20,80,0,64,3,15,9,0) #雲
        pyxel.blt(100,60,0,64,3,15,9,0)
        pyxel.blt(160,70,0,64,3,15,9,0)           # 100 24 123 62
        
        
        # 人魂1を描く
        pyxel.blt(self.bx-7,self.by-10,0,82,25,12,20,0)
        # 人魂2を描く
        pyxel.blt(self.cx-10,self.cy-10,0,86,72,106,92,0)
        
        # 時間で終了
        if self.time_up-self.time/30 <= 0:
            pyxel.rect(0,0,200,200,2)
            pyxel.text(80,60, "TIME UP", 10)   # (始点座標 x, 始点座標 y, 文字（アルファベット限定）, 色)
            pyxel.text(80,80, f"SCORE : {self.score}", 10)   # (始点座標 x, 始点座標 y, 文字（アルファベット限定）, 色)
            if self.score >= 1800:
                pyxel.text(70,130, "You are genius", 10)
                pyxel.blt(150+move[self.time%37],130+move[self.time%37], 0,35,40,25,20,0)   # 大きな幽霊
            elif self.score >= 1500:
                pyxel.text(65,130, "You are not bad", 10) 
                pyxel.blt(150+move[self.time%37],130,0,6,18,20,11,0)     # ネコ 
            else:
                pyxel.text(50,130, "You are not good enough", 10) 
                pyxel.blt(150+move[self.time%37], 130,1 ,63, 14, 43, 50, 0)  # 死神
                
        else:    
            # goastを描く
            pyxel.blt(self.ghost1_x-7, self.ghost1_y-7+move[self.time%37], 0,40,96,15,15,0)    # 小さな幽霊 
            pyxel.blt(self.ghost2_x-12+move[self.time%37], self.ghost2_y-10+move[self.time%37], 0,35,40,25,20,0)  # 大きな幽霊  
            pyxel.blt(self.ghost3_x-9+move[self.time%37], self.ghost3_y-10,0,100,9,24,30,0)     # ネコ
            pyxel.blt(self.ghost4_x-8+move[self.time%37], self.ghost4_y-10,0,38,9,20,13,0)     # 黒ネコ
            pyxel.blt(self.ghost5_x-21, self.ghost5_y-25+move[self.time%37], 1 ,8, 14, 43, 50, 0)   # 死神を描く
            pyxel.blt(self.ghost6_x-7, self.ghost6_y-18, 0 ,152, 15, 15, 36, self.colk)     # 透明人間を描く
            
            # ヒットしたときを描く            
            pyxel.blt(self.hitt1_x-7, self.hitt1_y-7,0,40,112,15,15,0)   # 小さな幽霊
            pyxel.blt(self.hitt2_x-12, self.hitt2_y-10,0,35,64,25,20,0)  # 大きな幽霊            
            pyxel.blt(self.hitt3_x-9, self.hitt3_y-10,0,100,42,23,20,0)    # ネコ
            pyxel.blt(self.hitt4_x-9, self.hitt4_y-10,0,6,35,20,11,0)    # 黒ネコ
            pyxel.blt(self.hitt5_x-21, self.hitt5_y-25,1 ,63, 14, 43, 50,0 ) # 死神
            pyxel.blt(self.hitt6_x-7, self.hitt6_y-18, 0 ,176, 8, 15, 36, 0)     # 透明人間を描く
            #砂時計とヒットした時の砂時計
            pyxel.blt(self.sunax-7, self.sunay-7,0 ,129, 24, 13, 13,0 ) # 砂時計
            pyxel.blt(self.hitt7_x-7, self.hitt7_y-7,0 ,129, 8, 13, 13,0 ) # 逆さの砂時計
            #pyxel.blt(self.hitt4_x-21, self.hitt4_y-25,1 ,63, 14, 43, 50, ) # 死神
            
            
            # 点数を表示
            pyxel.text(10, 10, f" SCORE:{self.score} 点", 10)     # (始点座標 x, 始点座標 y, 文字（アルファベット限定）, 色)

            #　時間を表示
            pyxel.text(10, 20, f" time:{int(self.time_up-self.time/30)} 秒", 10)     # (始点座標 x, 始点座標 y, 文字（アルファベット限定）, 色)
App()
