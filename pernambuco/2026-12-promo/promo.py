#!/usr/bin/env python3
# Campanha relâmpago 10 a 20/12/2026: girar a frota parada com locações devolvidas até 20/12 (motor v3).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pecas import *

LEGP = 'Promoção para locações com devolução até 20/12/2026, conforme disponibilidade da frota.'
PROMO = {
 'q1_promo_relampago': dict(dur=14.0, legal=LEGP, cenas=[
    (0, 4.4, C_titulo('SÓ ATÉ <em>20/12</em>', 'Promoção', 'relâmpago', 175, 'preço especial', chip_cor=VM), ('banner_suv',)),
    (4.4, 9.3, C_lista('COMO FUNCIONA', ['Retire já, nesta semana', 'Devolva até 20/12', 'Diária com preço especial', 'Chame agora no WhatsApp'], VM), ('carros',)),
    (9.3, 14.0, C_cta('Garanta antes que acabe', 'chama agora', 150, 'Frota limitada para a promoção.'), ('suv_olinda',))]),
 'q2_ultima_hora': dict(dur=15.5, legal=LEGP, cenas=[
    (0, 4.0, C_titulo('PROMOÇÃO <em>DA SEMANA</em>', 'Viagem de', 'última hora?', 150, 'a gente resolve', chip_cor=VM), ('praia',)),
    (4.0, 8.0, C_numero('DEVOLVA ATÉ', '20', '/12', None, 'e pague <b>preço especial</b> na diária', VM, 300), ('carros',)),
    (8.0, 11.3, C_lista('BORA APROVEITAR', ['Fim de semana na praia', 'Família chegando pro Natal', 'Carro reserva pro trabalho'], AZ), ('familia',)),
    (11.3, 15.5, C_cta('Fale agora com a gente', 'no WhatsApp', 140, 'Frota limitada para a promoção.'), ('banner_suv',))]),
 'q3_ultimos_dias': dict(dur=14.0, legal=LEGP, cenas=[
    (0, 4.4, C_titulo('ÚLTIMOS <em>DIAS</em>', 'A promoção', 'acaba dia 20', 140, 'corre!', chip_cor=VM), ('suv_olinda',)),
    (4.4, 9.3, C_lista('AINDA DÁ TEMPO', ['Carros prontos para retirar', 'Retirada em Boa Viagem', 'Devolução até 20/12', 'Preço especial na diária'], VE), ('frota',)),
    (9.3, 14.0, C_cta('Não deixa pra depois', 'chama agora', 150, 'Frota limitada para a promoção.'), ('banner_suv',))]),
}
PECAS.update(PROMO)

if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'prev':
        nome, fmt = sys.argv[2], sys.argv[3]; ts = [float(x) for x in sys.argv[4].split(',')]
        print(fazer(nome, fmt, saida=f'/home/claude/promo/{nome}_{fmt}.mp4', frames=ts))
    else:
        for item in sys.argv[2:]:
            nome, fmt = item.split(':'); print(fazer(nome, fmt, saida=f'/home/claude/promo/sem_trilha/{nome}_{fmt}.mp4'))
