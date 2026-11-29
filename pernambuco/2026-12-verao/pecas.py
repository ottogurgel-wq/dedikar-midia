#!/usr/bin/env python3
# Peças de 01 a 14/12/2026 (alta temporada), usando o motor v3.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor import *

def C_titulo(chip_txt, l1, pal, psize=140, scr=None, sub_txt=None, chip_cor=VE, scls='gw'):
    def f(p, t, t1):
        h = chip(p, chip_txt, t, chip_cor) if chip_txt else ''
        h += f"<div style='margin-top:{p.px(20)}px'></div>"
        if l1: h += linha(p, l1, t+.2)
        if pal: h += f"<div style='line-height:1.02;font-weight:900;letter-spacing:-4px;margin-top:4px;animation:{p.a('shake',.3,t+.55,'none','linear')}'>{palavras(p, pal, t+.4, psize)}</div>"
        if scr: h += script(p, scr, t+1.0, 92 if len(scr) < 18 else 74)
        if sub_txt: h += sub(p, sub_txt, t+1.35)
        return h
    return f
def C_lista(chip_txt, itens, chip_cor=AZ, titulo=None):
    def f(p, t, t1):
        h = chip(p, chip_txt, t, chip_cor) if chip_txt else ''
        if titulo: h += f"<div style='margin-top:{p.px(14)}px;font-weight:900;letter-spacing:-2px'>{palavras(p, titulo, t+.2, 84)}</div>"
        h += lista(p, itens, t+.55, size=48 if p.fmt == '45' else 50)
        return h
    return f
def C_numero(chip_txt, alvo, unidade, nome=None, sub_txt=None, chip_cor=VE, size=280):
    def f(p, t, t1):
        h = chip(p, chip_txt, t, chip_cor) if chip_txt else ''
        if nome: h += f"<div style='margin-top:{p.px(16)}px;line-height:1;font-weight:900;letter-spacing:-3px'>{palavras(p, nome, t+.2, 110)}</div>"
        h += f"<div style='margin-top:{p.px(8)}px'>{odometro(p, alvo, t+.6, size, unidade)}</div>"
        if sub_txt: h += sub(p, sub_txt, t+1.9)
        return h
    return f
def C_cta(l1, pal=None, psize=120, sub_txt=None):
    def f(p, t, t1):
        p.som('riser', t-1.0, .35)
        h = linha(p, l1, t, 70)
        if pal: h += f"<div style='line-height:1.02;font-weight:900;letter-spacing:-3px'>{palavras(p, pal, t+.25, psize)}</div>"
        if sub_txt: h += sub(p, sub_txt, t+.6, 36)
        h += f"<div style='margin-top:{p.px(40)}px'>{cta(p, t+.8)}</div>"
        return h
    return f

LEG = 'Reservas pelo site com mínimo de 3 diárias. Sujeito à disponibilidade.'
PECAS = {
 'p01_verao_chegou': dict(dur=13.5, legal=LEG, cenas=[
    (0, 4.3, C_titulo('DEZEMBRO', 'Chegou o', 'verão!', 200, 'bora pra estrada'), ('praia',)),
    (4.3, 9.0, C_lista('SEU CARRO DO VERÃO', ['Reserve com antecedência', 'Mínimo de 3 diárias pelo site', 'Retirada em Boa Viagem', 'Pague no Pix ou no cartão']), ('banner_suv',)),
    (9.0, 13.5, C_cta('Seu verão começa', 'aqui', 190), ('suv_olinda',))]),
 'p02_reels_roteiro_verao': dict(dur=21.0, legal='Distâncias aproximadas a partir do Recife.', cenas=[
    (0, 3.8, C_titulo('ROTEIRO DE <em>VERÃO</em>', 'Saindo do Recife', '3 praias', 190, 'pra ir de carro'), ('praia',)),
    (3.8, 7.8, C_numero('PARADA 01', '60', 'km', 'Porto de Galinhas', 'aprox. do Recife', VD), ('familia',)),
    (7.8, 11.8, C_numero('PARADA 02', '110', 'km', 'Carneiros', 'aprox. do Recife', AZ), ('suv_olinda',)),
    (11.8, 15.8, C_numero('PARADA 03', '130', 'km', 'Maragogi', 'aprox. do Recife', VM), ('carros',)),
    (15.8, 21.0, C_cta('Escolha o destino,', 'a gente leva', 140), ('banner_suv',))]),
 'p03_aeroporto': dict(dur=13.5, legal=LEG, cenas=[
    (0, 4.3, C_titulo('CHEGOU EM <em>RECIFE?</em>', 'Do avião', 'pro volante', 160, 'sem complicação'), ('aeroporto',)),
    (4.3, 9.0, C_lista('SIMPLES ASSIM', ['Retirada em Boa Viagem', 'Pertinho do aeroporto', 'Carros revisados', 'Atendimento no WhatsApp'], VD), ('carros',)),
    (9.0, 13.5, C_cta('Reserve antes', 'de embarcar', 140), ('banner_suv',))]),
 'p04_assistencia_24h': dict(dur=15.5, legal='Assistência e manutenção para clientes com locação ativa.', cenas=[
    (0, 3.8, C_titulo('NA <em>ESTRADA</em>', 'Você nunca', 'está sozinho', 150, 'a gente cuida'), ('suv_olinda',)),
    (3.8, 7.8, C_numero('ASSISTÊNCIA', '24', 'h', None, 'Assistência e manutenção: <b>81 99971-0020</b>', VM, 320), ('revisao',)),
    (7.8, 11.3, C_lista('VIAJE TRANQUILO', ['Assistência 24 horas', 'Manutenção em dia', 'Frota revisada'], VE), ('frota',)),
    (11.3, 15.5, C_cta('Pegue a estrada', 'com segurança', 130), ('banner_suv',))]),
 'p05_reels_checklist': dict(dur=20.0, legal='', cenas=[
    (0, 3.8, C_titulo('CHECKLIST DE <em>FÉRIAS</em>', 'Antes de', 'pegar a estrada', 140, 'salva esse vídeo'), ('familia',)),
    (3.8, 9.3, C_lista('DOCUMENTOS E CARRO', ['CNH dentro da validade', 'Documentos à mão', 'Condutor adicional cadastrado', 'Fotos do carro na retirada'], AZ), ('carros',)),
    (9.3, 14.0, C_lista('PRA VIAGEM', ['Roteiro e paradas definidos', 'Protetor solar e água', 'Sair cedo e fugir do trânsito'], VD), ('praia',)),
    (14.0, 20.0, C_cta('Só falta', 'o carro', 170), ('banner_suv',))]),
 'p06_site_3_passos': dict(dur=13.5, legal=LEG, cenas=[
    (0, 4.3, C_numero('PELO <em>SITE</em>', '3', 'passos', 'Reserve em', None, AZ, 300), ('celular',)),
    (4.3, 8.8, C_lista('É RÁPIDO', ['1 · Local e datas', '2 · Escolha o carro', '3 · Pague no Pix ou cartão'], VD), ('celular',)),
    (8.8, 13.5, C_cta('Ou chama a gente', None, sub_txt='Reservas pelo site com mínimo de 3 diárias.'), ('banner_suv',))]),
 'p07_natal_reveillon': dict(dur=13.5, legal=LEG, cenas=[
    (0, 4.3, C_titulo('NATAL E <em>RÉVEILLON</em>', 'Fim de ano', 'na estrada', 165, 'com a família'), ('familia',)),
    (4.3, 9.0, C_titulo('FIM DE ANO', None, 'Reserve agora', 128, None, 'Retirada em Boa Viagem, perto do aeroporto.', VM), ('suv_olinda',)),
    (9.0, 13.5, C_cta('Garanta o seu', 'carro', 190), ('banner_suv',))]),
}

def fazer(nome, fmt, saida=None, frames=None):
    d = PECAS[nome]; p = Peca(fmt)
    html = montar(p, d['cenas'], d['legal'])
    saida = saida or f"/home/claude/entrega/dezembro/{nome}_{fmt}.mp4"
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    return renderizar(p, html, saida, d['dur'], frames)

if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'prev':
        nome, fmt = sys.argv[2], sys.argv[3]; ts = [float(x) for x in sys.argv[4].split(',')]
        print(fazer(nome, fmt, frames=ts))
    else:
        for item in sys.argv[2:]:
            nome, fmt = item.split(':'); fazer(nome, fmt)
