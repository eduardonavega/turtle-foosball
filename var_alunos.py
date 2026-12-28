import foosball_alunos
import turtle


def le_replay(nome_ficheiro):
    replay = {
        'bola': [],
        'jogador_vermelho': [],
        'jogador_azul': []
    }

    with open(nome_ficheiro, 'r') as file:
        linhas = file.readlines()
              
        # Dividir cada linha nos elementos correspondentes
        xy_bola = linhas[0].split(';')
        xy_bola2=()


        for i in range(len(xy_bola)-1):
            
            xy_bola_separado = xy_bola[i].split(',')
            
            xy_bola2 = (float(xy_bola_separado[0]), float(xy_bola_separado[1]))
            
            replay['bola'].append(xy_bola2)
            
   

        
        xy_jv =  linhas[1].strip().split(';')
        
        xy_jv2 = ()
        
        
        for i in range(len(xy_jv)-1):
            
            xy_jv_separado = xy_jv[i].split(',')
            
            xy_jv2 = (float(xy_jv_separado[0]), float(xy_jv_separado[1]))
            
            replay['jogador_vermelho'].append(xy_jv2)
            
            
        xy_ja =  linhas[2].strip().split(';')            
            
            
        xy_ja2 = ()
            
            
        for i in range(len(xy_ja)-1):
            
            xy_ja_separado = xy_ja[i].split(',')
            
            xy_ja2 = (float(xy_ja_separado[0]), float(xy_ja_separado[1]))
            
            replay['jogador_azul'].append(xy_ja2)
        
            
            


    return replay


r'''
Função que recebe o nome de um ficheiro contendo um replay, e que deverá 
retornar um dicionário com as seguintes chaves:
bola - lista contendo tuplos com as coordenadas xx e yy da bola
jogador_vermelho - lista contendo tuplos com as coordenadas xx e yy da do jogador\_vermelho
jogador_azul - lista contendo tuplos com as coordenadas xx e yy da do jogador\_azul
'''

def desenhar_var():
    texto_var = turtle.Turtle()
    texto_var.hideturtle()
    texto_var.penup()
    texto_var.color("black")
    texto_var.goto(0, 200)  # Posição do texto "VAR"
    texto_var.write("VAR", align="center", font=("Arial", 40, "bold"))


def main():
    estado_jogo = foosball_alunos.init_state()
    foosball_alunos.setup(estado_jogo, False)
    replay = le_replay('replay_golo_jv_3_ja_0.txt')
    desenhar_var()
    for i in range(len(replay['bola'])):
        estado_jogo['janela'].update()
        estado_jogo['jogador_vermelho'].setpos(replay['jogador_vermelho'][i])
        estado_jogo['jogador_azul'].setpos(replay['jogador_azul'][i])
        estado_jogo['bola']['objeto'].setpos(replay['bola'][i])
    estado_jogo['janela'].exitonclick()


if __name__ == '__main__':
    main()