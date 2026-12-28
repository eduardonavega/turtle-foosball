import turtle as t
import functools
import random


LARGURA_JANELA = 1024
ALTURA_JANELA = 600
DEFAULT_TURTLE_SIZE = 40
DEFAULT_TURTLE_SCALE = 3
RAIO_JOGADOR = DEFAULT_TURTLE_SIZE / DEFAULT_TURTLE_SCALE
RAIO_BOLA = DEFAULT_TURTLE_SIZE / 2
PIXEIS_MOVIMENTO = 90
LADO_MAIOR_AREA = ALTURA_JANELA / 3
LADO_MENOR_AREA = 50
RAIO_MEIO_CAMPO = LADO_MAIOR_AREA / 4
START_POS_BALIZAS = ALTURA_JANELA / 4
BOLA_START_POS = (5,5)


# Funções responsáveis pelo movimento dos jogadores no ambiente. 
# O número de unidades que o jogador se pode movimentar é definida pela constante 
# PIXEIS_MOVIMENTO. As funções recebem um dicionário que contém o estado 
# do jogo e o jogador que se está a movimentar. 

def jogador_cima(estado_jogo, jogador):
    jogador_atual = estado_jogo[jogador]
    limite_superior = (ALTURA_JANELA / 2) - PIXEIS_MOVIMENTO  # Leva em conta o raio do jogador para o limite
    if jogador_atual.ycor() < limite_superior:
        jogador_atual.setheading(90)  # Define a orientação para cima
        jogador_atual.fd(PIXEIS_MOVIMENTO)  # Move para cima com base na constante de movimento
        
    return jogador_atual

    

def jogador_baixo(estado_jogo, jogador):
    jogador_atual = estado_jogo[jogador]
    limite_inferior = -(ALTURA_JANELA / 2) + PIXEIS_MOVIMENTO  # Leva em conta o raio do jogador para o limite
    if jogador_atual.ycor() > limite_inferior:
        jogador_atual.setheading(270)  # Define a orientação para baixo
        jogador_atual.fd(PIXEIS_MOVIMENTO)  # Move para baixo com base na constante de movimento
    
    return jogador_atual

    
def jogador_direita(estado_jogo, jogador):
    jogador_atual = estado_jogo[jogador]
    limite_direito = (LARGURA_JANELA / 2) - PIXEIS_MOVIMENTO  # Leva em conta o raio do jogador para o limite
    if jogador_atual.xcor() < limite_direito:
        jogador_atual.setheading(0)  # Define a orientação para a direita
        jogador_atual.fd(PIXEIS_MOVIMENTO)  # Move para a direita com base na constante de movimento

    return jogador_atual

def jogador_esquerda(estado_jogo, jogador):
    jogador_atual = estado_jogo[jogador]
    limite_esquerdo = -(LARGURA_JANELA / 2) + PIXEIS_MOVIMENTO  # Leva em conta o raio do jogador para o limite
    if jogador_atual.xcor() > limite_esquerdo:
        jogador_atual.setheading(180)  # Define a orientação para a esquerda
        jogador_atual.fd(PIXEIS_MOVIMENTO)  # Move para a esquerda com base na constante de movimento
    
    return jogador_atual

    
def desenha_linhas_campo():
    
    t.up()
    t.hideturtle()
    t.pensize(10)
    t.color("white")
    
    #linha do meio
   
    t.goto(0,- ALTURA_JANELA/2)
    t.seth(90)
    t.down()
    t.fd(ALTURA_JANELA)
    t.seth(0)   
    t.up()
    
    #circulo do meio
       
    t.goto(0, -RAIO_MEIO_CAMPO*2) 
    t.down()
    t.circle(RAIO_MEIO_CAMPO*2)
    t.up()
    
    #balizas:
    
        #baliza esquerda
    
    t.goto(-LARGURA_JANELA/2,-LADO_MAIOR_AREA/2)
    t.down()
    
    t.fd(LADO_MENOR_AREA)
    t.left(90)
    t.fd(LADO_MAIOR_AREA)
    t.left(90)
    t.fd(LADO_MENOR_AREA)
    
    t.up()
    
        #baliza direita
    
    t.goto(LARGURA_JANELA/2,-LADO_MAIOR_AREA/2)
    t.down()
    t.seth(180)
    
    t.fd(LADO_MENOR_AREA)
    t.rt(90)
    t.fd(LADO_MAIOR_AREA)
    t.rt(90)
    t.fd(LADO_MENOR_AREA)
    
    t.up()    



def criar_bola():
    # Cria a bola
    bola = t.Turtle()
    bola.up()
    bola.shape("circle")
    bola.color("black")


    bola.pensize(RAIO_BOLA*2)
    bola.goto(BOLA_START_POS)
    
    
    # Fazer normalizaçao do vetor 
    
    
    xx = random.uniform(-1, 1)
    yy = random.uniform(-1, 1)

    modulo = (xx**2 + yy**2)**0.5
    xxx = xx/modulo 
    yyy = yy/modulo


    
    # Cria o dicionário com informações da bola
    info_bola = {
        'objeto': bola,
        'direcao_x': xxx ,
        'direcao_y': yyy ,
        'posicao_anterior': None
    }
    

    return info_bola

'''
Função responsável pela criação da bola. 
Deverá considerar que esta tem uma forma redonda, é de cor preta, 
começa na posição BOLA_START_POS com uma direção aleatória. 
Deverá ter em conta que a velocidade da bola deverá ser superior à dos jogadores. 
A função deverá devolver um dicionário contendo 4 elementos: o objeto bola, 
a sua direção no eixo dos xx, a sua direção no eixo dos yy, 
e um elemento inicialmente a None que corresponde à posição anterior da mesma.'''    


def cria_jogador(x_pos_inicial, y_pos_inicial, cor):
    
    
  
    jogador = t.Turtle()
    jogador.up()
    jogador.goto(x_pos_inicial, y_pos_inicial)
    jogador.color(cor)
    jogador.shape("circle")
    jogador.shapesize( stretch_wid=DEFAULT_TURTLE_SCALE, stretch_len=DEFAULT_TURTLE_SCALE)      


    return jogador
    
    
    
''' Função responsável por criar e devolver o objeto que corresponde a um jogador (um objecto Turtle). 
A função recebe 3 argumentos que correspondem às coordenadas da posição inicial 
em xx e yy, e a cor do jogador. A forma dos jogadores deverá ser um círculo, 
cujo seu tamanho deverá ser definido através da função shapesize
do módulo \texttt{turtle}, usando os seguintes parâmetros: 
stretch_wid=DEFAULT_TURTLE_SCALE, stretch_len=DEFAULT_TURTLE_SCALE. '''
    



def init_state():
    estado_jogo = {}
    estado_jogo['bola'] = None
    estado_jogo['jogador_vermelho'] = None
    estado_jogo['jogador_azul'] = None
    estado_jogo['var'] = {
        'bola' : [],
        'jogador_vermelho' : [],
        'jogador_azul' : [],
    }
    estado_jogo['pontuacao_jogador_vermelho'] = 0
    estado_jogo['pontuacao_jogador_azul'] = 0
    return estado_jogo

def cria_janela():
    #create a window and declare a variable called window and call the screen()
    window=t.Screen()
    window.title("Foosball Game")
    window.bgcolor("green")
    window.setup(width = LARGURA_JANELA,height = ALTURA_JANELA)
    window.tracer(0)
    return window

def cria_quadro_resultados():
    #Code for creating pen for scorecard update
    quadro=t.Turtle()
    quadro.speed(0)
    quadro.color("white")
    quadro.penup()
    quadro.hideturtle()
    quadro.goto(0,260)
    quadro.write("Player A: 0\tPlayer B: 0 ", align="center", font=('Comic Sans MS',24,"bold"))
    return quadro


def terminar_jogo(estado_jogo):

    '''
     Função responsável por terminar o jogo. Nesta função, deverá atualizar o ficheiro 
     ''historico_resultados.csv'' com o número total de jogos até ao momento, 
     e o resultado final do jogo. Caso o ficheiro não exista, 
     ele deverá ser criado com o seguinte cabeçalho: 
     NJogo,JogadorVermelho,JogadorAzul.
    '''
    
    
    
    resultado_final = f"{estado_jogo['pontuacao_jogador_vermelho']}, {estado_jogo['pontuacao_jogador_azul']}"    
    
    with open('historico_resultados.csv', 'a+') as file:
        
        file.seek(0)
        lines = file.readlines()

   
        # Se não houver linhas no arquivo, adiciona cabeçalho e inicia o ID com 1
        if len(lines) == 0:
            file.write("NJogo, JogadorVermelho, JogadorAzul\n")
            novo_id = 1
        else:
            # Obtém o ID do último jogo e incrementa em 1 para o próximo
            ultimo_jogo = lines[-1].split(',')[0]
            novo_id = int(ultimo_jogo) + 1

        # Adiciona o resultado final do jogo ao arquivo
        file.write(f"{novo_id}, {resultado_final}\n")
    
    
    print("Adeus")
    estado_jogo['janela'].bye()

def setup(estado_jogo, jogar):
    janela = cria_janela()
    #Assign keys to play
    janela.listen()
    if jogar:
        janela.onkeypress(functools.partial(jogador_cima, estado_jogo, 'jogador_vermelho') ,'w')
        janela.onkeypress(functools.partial(jogador_baixo, estado_jogo, 'jogador_vermelho') ,'s')
        janela.onkeypress(functools.partial(jogador_esquerda, estado_jogo, 'jogador_vermelho') ,'a')
        janela.onkeypress(functools.partial(jogador_direita, estado_jogo, 'jogador_vermelho') ,'d')
        janela.onkeypress(functools.partial(jogador_cima, estado_jogo, 'jogador_azul') ,'Up')
        janela.onkeypress(functools.partial(jogador_baixo, estado_jogo, 'jogador_azul') ,'Down')
        janela.onkeypress(functools.partial(jogador_esquerda, estado_jogo, 'jogador_azul') ,'Left')
        janela.onkeypress(functools.partial(jogador_direita, estado_jogo, 'jogador_azul') ,'Right')
        janela.onkeypress(functools.partial(terminar_jogo, estado_jogo) ,'Escape')
        quadro = cria_quadro_resultados()
        estado_jogo['quadro'] = quadro
    desenha_linhas_campo()
    bola = criar_bola()
    jogador_vermelho = cria_jogador(-((ALTURA_JANELA / 2) + LADO_MENOR_AREA), 0, "red")
    jogador_azul = cria_jogador(((ALTURA_JANELA / 2) + LADO_MENOR_AREA), 0, "blue")
    estado_jogo['janela'] = janela
    estado_jogo['bola'] = bola
    estado_jogo['jogador_vermelho'] = jogador_vermelho
    estado_jogo['jogador_azul'] = jogador_azul


def update_board(estado_jogo):
    estado_jogo['quadro'].clear()
    estado_jogo['quadro'].write("Player A: {}\tPlayer B: {} ".format(estado_jogo['pontuacao_jogador_vermelho'], estado_jogo['pontuacao_jogador_azul']),align="center",font=('Comic Sans MS',24,"bold"))

def movimenta_bola(estado_jogo):
    bola = estado_jogo['bola']['objeto']
    velocidade = 2
    novo_x = estado_jogo['bola']['direcao_x']/velocidade
    novo_y = estado_jogo['bola']['direcao_y']/velocidade
    

    bola.goto(bola.xcor()+ novo_x , bola.ycor()+ novo_y)  
    


    
    '''
    Função responsável pelo movimento da bola que deverá ser feito tendo em conta a
    posição atual da bola e a direção em xx e yy.
    '''

def verifica_colisoes_ambiente(estado_jogo):

#Colisões da bola:


    bola = estado_jogo['bola']['objeto']
    direcao_x = estado_jogo['bola']['direcao_x']
    direcao_y = estado_jogo['bola']['direcao_y']
    
    # Coordenadas da bola
    x_bola = bola.xcor()
    y_bola = bola.ycor()
    
    # Limites do campo
    limite_superior = ALTURA_JANELA / 2
    limite_inferior = -ALTURA_JANELA / 2
    limite_direito = LARGURA_JANELA / 2
    limite_esquerdo = -LARGURA_JANELA / 2
    
    # Verifica colisão com a parte de cima e de baixo do campo e atualiza a direção da bola
    if y_bola > limite_superior or y_bola < limite_inferior:
        estado_jogo['bola']['direcao_y'] *= -1  # Inverte a direção no eixo Y
        
        
    # Verifica colisão com a parte da esquerda e da direita do campo e atualiza a direção da bola
    if x_bola > limite_direito or x_bola < limite_esquerdo:
        
        # Verifica se a bola está fora da zona das balizas
        if y_bola > (LADO_MAIOR_AREA / 2) or y_bola < -(LADO_MAIOR_AREA / 2):
            estado_jogo['bola']['direcao_x'] *= -1  # Inverte a direção no eixo X
               
    
    
    
    '''
    Função responsável por verificar se há colisões com os limites do ambiente, 
    atualizando a direção da bola. Não se esqueça de considerar que nas laterais, 
    fora da zona das balizas, a bola deverá inverter a direção onde atingiu o limite.
    '''



    
def verifica_golo_jogador_vermelho(estado_jogo):
    
    bola = estado_jogo['bola']['objeto']
    limite_direito = LARGURA_JANELA / 2 
    # Coordenadas da bola
    x_bola = bola.xcor()
    y_bola = bola.ycor()    
    golo_vermelho = (y_bola <= (LADO_MAIOR_AREA / 2) and y_bola >= -(LADO_MAIOR_AREA / 2)) and x_bola >= limite_direito
    # Verificação da condição de gol do jogador vermelho
    if golo_vermelho:
        exibe_mensagem_gol('Vermelho')  # Chama a função para exibir a mensagem de gol
        estado_jogo['pontuacao_jogador_vermelho'] += 1 
        estado_jogo['bola']['objeto'].hideturtle()  # Apaga a bola anterior
        estado_jogo['bola'] = criar_bola()
        update_board(estado_jogo)  # Atualiza o placar após o gol



    
        # Criação do arquivo para análise do VAR
        total_golos_vermelhos = estado_jogo['pontuacao_jogador_vermelho']
        total_golos_azuis = estado_jogo['pontuacao_jogador_azul']
        filename = f"replay_golo_jv_{total_golos_vermelhos}_ja_{total_golos_azuis}.txt"
        
        
        # Obtém as informações necessárias para o arquivo VAR
        
        with open(filename, 'w') as file:
            for posicao in estado_jogo["var"]["bola"]:
                file.write(f"{posicao[0]},{posicao[1]};")
            file.write("\n")
            for posicao in estado_jogo["var"]["jogador_vermelho"]:
                file.write(f"{posicao[0]},{posicao[1]};") 
            file.write("\n")
            for posicao in estado_jogo["var"]["jogador_azul"]:
                file.write(f"{posicao[0]},{posicao[1]};")         


    '''
    Função responsável por verificar se um determinado jogador marcou golo. 
    Para fazer esta verificação poderá fazer uso das constantes: 
    LADO_MAIOR_AREA e 
    START_POS_BALIZAS. 
    Note que sempre que há um golo, deverá atualizar a pontuação do jogador, 
    criar um ficheiro que permita fazer a análise da jogada pelo VAR, 
    e reiniciar o jogo com a bola ao centro. 
    O ficheiro para o VAR deverá conter todas as informações necessárias 
    para repetir a jogada, usando as informações disponíveis no objeto 
    estado_jogo['var']. O ficheiro deverá ter o nome 
    
    replay_golo_jv_[TotalGolosJogadorVermelho]_ja_[TotalGolosJogadorAzul].txt 
    
    onde [TotalGolosJogadorVermelho], [TotalGolosJogadorAzul] 
    deverão ser substituídos pelo número de golos marcados pelo jogador vermelho 
    e azul, respectivamente. Este ficheiro deverá conter 3 linhas, estruturadas 
    da seguinte forma:
    Linha 1 - coordenadas da bola;
    Linha 2 - coordenadas do jogador vermelho;
    Linha 3 - coordenadas do jogador azul;
    
    Em cada linha, os valores de xx e yy das coordenadas são separados por uma 
    ',', e cada coordenada é separada por um ';'.
    '''


def verifica_golo_jogador_azul(estado_jogo):
    
    
    bola = estado_jogo['bola']['objeto']
    limite_esquerdo = -LARGURA_JANELA / 2 
    # Coordenadas da bola
    x_bola = bola.xcor()
    y_bola = bola.ycor()    
    golo_azul = (y_bola <= (LADO_MAIOR_AREA / 2) and y_bola >= -(LADO_MAIOR_AREA / 2)) and x_bola <= limite_esquerdo
    
    # Verificação da condição de gol do jogador azul

    if golo_azul:
        exibe_mensagem_gol('Azul')  # Chama a função para exibir a mensagem de gol
        estado_jogo['pontuacao_jogador_azul'] += 1 
        estado_jogo['bola']['objeto'].hideturtle()  # Apaga a bola anterior
        estado_jogo['bola'] = criar_bola()
        update_board(estado_jogo)  # Atualiza o placar após o gol


          
    
        # Criação do arquivo para análise do VAR
        total_golos_vermelhos = estado_jogo['pontuacao_jogador_vermelho']
        total_golos_azuis = estado_jogo['pontuacao_jogador_azul']
        filename = f"replay_golo_jv_{total_golos_vermelhos}_ja_{total_golos_azuis}.txt"
            
            
        # Obtém as informações necessárias para o arquivo VAR
            
        with open(filename, 'w') as file:
            for posicao in estado_jogo["var"]["bola"]:
                file.write(f"{posicao[0]}, {posicao[1]}; ")
            file.write("\n")
            for posicao in estado_jogo["var"]["jogador_vermelho"]:
                file.write(f"{posicao[0]}, {posicao[1]}; ") 
            file.write("\n")
            for posicao in estado_jogo["var"]["jogador_azul"]:
                file.write(f"{posicao[0]}, {posicao[1]}; ")         

  
    
    '''
    Função responsável por verificar se um determinado jogador marcou golo. 
    Para fazer esta verificação poderá fazer uso das constantes: 
    LADO_MAIOR_AREA e 
    START_POS_BALIZAS. 
    Note que sempre que há um golo, deverá atualizar a pontuação do jogador, 
    criar um ficheiro que permita fazer a análise da jogada pelo VAR, 
    e reiniciar o jogo com a bola ao centro. 
    O ficheiro para o VAR deverá conter todas as informações necessárias 
    para repetir a jogada, usando as informações disponíveis no objeto 
    estado_jogo['var']. O ficheiro deverá ter o nome 
    
    replay_golo_jv_[TotalGolosJogadorVermelho]_ja_[TotalGolosJogadorAzul].txt 
    
    onde [TotalGolosJogadorVermelho], [TotalGolosJogadorAzul] 
    deverão ser substituídos pelo número de golos marcados pelo jogador vermelho 
    e azul, respectivamente. Este ficheiro deverá conter 3 linhas, estruturadas 
    da seguinte forma:
    Linha 1 - coordenadas da bola;
    Linha 2 - coordenadas do jogador vermelho;
    Linha 3 - coordenadas do jogador azul;
    
    Em cada linha, os valores de xx e yy das coordenadas são separados por uma 
    ',', e cada coordenada é separada por um ';'.
    '''


def verifica_golos(estado_jogo):
    verifica_golo_jogador_vermelho(estado_jogo)
    verifica_golo_jogador_azul(estado_jogo)


    
def verifica_toque_jogador_azul(estado_jogo):
    distancia_minima_colisao = RAIO_JOGADOR + RAIO_BOLA  # Soma dos raios dos objetos

    # Obtém as coordenadas do jogador azul e da bola do estado do jogo
    jogador_azul_pos = estado_jogo['jogador_azul'].pos()
    bola_pos = estado_jogo['bola']['objeto'].pos()

    # Calcula a distância entre os objetos usando o teorema de Pitágoras
    distancia = (abs(jogador_azul_pos[0] - bola_pos[0]) ** 2 + abs(jogador_azul_pos[1] - bola_pos[1]) ** 2)**0.5

    # Verifica se a distância entre os objetos é menor que a distância mínima para colisão
    if distancia <= distancia_minima_colisao:
        # Se houver colisão, altera a direção da bola
        if estado_jogo['bola']['direcao_x']>=0:
            estado_jogo['bola']['direcao_x'] *= -1  # Inverte a direção no eixo X
            
        else: estado_jogo['bola']['direcao_y'] *= -1  # Inverte a direção no eixo Y     


        
    '''
    Função responsável por verificar se o jogador tocou na bola. 
    Sempre que um jogador toca na bola, deverá mudar a direção desta.
    '''


def verifica_toque_jogador_vermelho(estado_jogo):
    distancia_minima_colisao = RAIO_JOGADOR + RAIO_BOLA  # Soma dos raios dos objetos

    # Obtém as coordenadas do jogador vermelho e da bola do estado do jogo
    jogador_vermelho_pos = estado_jogo['jogador_vermelho'].pos()
    bola_pos = estado_jogo['bola']['objeto'].pos()

    # Calcula a distância entre os objetos usando o teorema de Pitágoras
    distancia = (abs(jogador_vermelho_pos[0] - bola_pos[0]) ** 2 + abs(jogador_vermelho_pos[1] - bola_pos[1]) ** 2)**0.5

    if distancia <= distancia_minima_colisao:
        # Se houver colisão, altera a direção da bola
        if estado_jogo['bola']['direcao_x']<=0:
            estado_jogo['bola']['direcao_x'] *= -1  # Inverte a direção no eixo X
            
        else: estado_jogo['bola']['direcao_y'] *= -1  # Inverte a direção no eixo Y 
  
    '''
    Função responsável por verificar se o jogador tocou na bola. 
    Sempre que um jogador toca na bola, deverá mudar a direção desta.
    '''

def exibe_mensagem_gol(jogador):
    mensagem = f"Golo do Jogador {jogador}!!!"
    mensagem2 = mensagem.upper()
    # Cria um objeto turtle para exibir a mensagem
    mensagem_gol = t.Turtle()
    mensagem_gol.color("black")
    mensagem_gol.penup()
    mensagem_gol.hideturtle()
    mensagem_gol.goto(0, 130)  # Posição da mensagem na tela
    mensagem_gol.write(mensagem2, align="center", font=("Comic Sans MS", 24, "bold"))
    t.update()  # Atualiza a tela para exibir a mensagem
    t.ontimer(mensagem_gol.clear, 1000)  # Limpa a mensagem após 1 segundo

def guarda_posicoes_para_var(estado_jogo):
    estado_jogo['var']['bola'].append(estado_jogo['bola']['objeto'].pos())
    estado_jogo['var']['jogador_vermelho'].append(estado_jogo['jogador_vermelho'].pos())
    estado_jogo['var']['jogador_azul'].append(estado_jogo['jogador_azul'].pos())


def main():
    estado_jogo = init_state()
    setup(estado_jogo, True)
    while True:
        estado_jogo['janela'].update()
        guarda_posicoes_para_var(estado_jogo)
        if estado_jogo['bola'] is not None:
            movimenta_bola(estado_jogo)
        verifica_colisoes_ambiente(estado_jogo)
        verifica_golos(estado_jogo)
        if estado_jogo['jogador_vermelho'] is not None:
            verifica_toque_jogador_azul(estado_jogo)
        if estado_jogo['jogador_azul'] is not None:
            verifica_toque_jogador_vermelho(estado_jogo)

if __name__ == '__main__':
    try:
        main()
    except (t.Terminator, t.TK.TclError):
        pass
