import pygame  

pygame.init()  

tela = pygame.display.set_mode((900, 800))  
pygame.display.set_caption("joguinho com Pygame")  

# Posição inicial do círculo
x, y = 150, 150  

# Velocidade inicial em X e Y
vel_x, vel_y = 0.3, 0.3

raio = 25

rodando = True  

while rodando:  
    for evento in pygame.event.get():  
        if evento.type == pygame.QUIT:  
            rodando = False  

    # Atualiza posição do círculo
    x += vel_x  
    y += vel_y  

    # Verifica colisão com as bordas da tela
    if x - raio <= 0 or x + raio >= 900:
        vel_x = -vel_x  # Inverte velocidade horizontal

    if y - raio <= 0 or y + raio >= 800:
        vel_y = -vel_y  # Inverte velocidade vertical

    # Preenche a tela com preto
    tela.fill((0, 0, 0))  

    # Desenha o círculo verde
    pygame.draw.circle(tela, (0, 255, 0), (int(x), int(y)), raio)

    pygame.display.update()  

pygame.quit()
