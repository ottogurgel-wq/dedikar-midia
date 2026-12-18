#!/usr/bin/env python3
# Peças v4 (18 a 31/12/2026), sem narração (decisão do Otto em 18/12): padrão visual da marca + fotos Gemini + trilha e efeitos novos.
# Uso: python3 pecas_v4.py reel <nome> [prev] | slides <nome> | todos
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_v4 import *

LEG = 'Imagens ilustrativas geradas por IA. Sujeito à disponibilidade.'
R = {}   # reels 9:16: cenas = (duração, cena, foto, posição)
R['r01_pov_recife'] = dict(trilha='trilha_frevo_pop', sfx=[('chave_carro', 0, 1.2, .45), ('metal_frevo', 3, .2, .5)], cenas=[
  (3.8, C_titulo('POV', 'Chegou no', 'Recife?', 190, 'seu carro já te espera', chip_cor=VM), 'pe_aeroporto', 'center 70%'),
  (3.8, C_titulo('O ROTEIRO', 'Do aeroporto', 'à beira-mar', 150, 'Boa Viagem', chip_cor=AZ), 'pe_boaviagem', 'center 65%'),
  (4.0, C_numero('EM UMA HORA', '60', 'min', 'Porto de Galinhas', 'aprox. saindo do Recife', VD, 260), 'pe_porto', 'center 45%'),
  (5.0, C_cta('Seu carro te espera', 'no Recife', 140, 'Retirada em Boa Viagem, pertinho do aeroporto.'), 'pe_pov', 'center 60%')])
R['r02_olinda'] = dict(trilha='trilha_frevo_pop', sfx=[('metal_frevo', 0, .3, .5), ('clique_foto', 1, 1.0, .5)], cenas=[
  (3.8, C_titulo('DOMINGO', 'Domingo em', 'Olinda', 200, 'no seu tempo', chip_cor=VM), 'pe_olinda', 'center 60%'),
  (4.6, C_lista('O ROTEIRO', ['Ladeiras e casarões', 'Mirante do Alto da Sé', 'Tapioca no fim da tarde'], AZ), 'pe_olinda', 'center 30%'),
  (5.0, C_cta('Seu domingo começa', 'aqui', 190, 'Reserve pelo WhatsApp.'), 'pe_pov', 'center 60%')])
R['r03_checklist'] = dict(trilha='trilha_frevo_pop', sfx=[('chave_carro', 1, .4, .45), ('porta_carro', 3, .2, .5)], cenas=[
  (3.6, C_titulo('ANTES DE SAIR', 'Checklist da', 'estrada', 190, 'salva esse vídeo', chip_cor=AZ), 'pe_checklist', 'center 50%'),
  (4.4, C_lista('DOCUMENTOS', ['CNH dentro da validade', 'Documentos à mão', 'Fotos do carro na retirada'], AZ), 'pe_checklist', 'center 25%'),
  (4.4, C_lista('NA ESTRADA', ['Roteiro definido', 'Protetor solar e água', 'Sair cedo, fugir do trânsito'], VD), 'pe_familia_viagem', 'center 50%'),
  (4.6, C_cta('Só falta', 'o carro', 190), 'pe_pov', 'center 60%')])
R['r04_natal_urgencia'] = dict(trilha='trilha_natal_tropical', sfx=[('sino_natal', 0, .3, .55), ('metal_frevo', 2, .1, .45)], cenas=[
  (3.8, C_titulo('NATAL', 'Ainda dá tempo', 'pro Natal', 190, 'a frota tá acabando', chip_cor=VM), 'pe_natal', 'center 60%'),
  (4.0, C_numero('FALTAM', '2', 'dias', None, 'para o Natal. Família chegando?', VM, 330), 'pe_recife_antigo', 'center 60%'),
  (5.0, C_cta('Garanta o seu', 'agora', 200, 'Retirada em Boa Viagem, pertinho do aeroporto.'), 'pe_aeroporto', 'center 70%')])
R['r05_feliz_natal'] = dict(trilha='trilha_natal_tropical', sfx=[('sino_natal', 0, .2, .6), ('sino_natal', 1, .2, .5)], cenas=[
  (4.6, C_titulo('BOAS FESTAS', 'Feliz', 'Natal!', 220, 'estrada boa e gente querida', chip_cor=VM), 'pe_natal', 'center 60%'),
  (4.4, C_titulo('COM CARINHO', 'Da família', 'Pernambuco Rent a Car', 78, 'para a sua', chip_cor=VE), 'pe_recife_antigo', 'center 60%'),
  (4.4, C_cta('Boas festas!', 'conte com a gente', 120), 'pe_familia_viagem', 'center 50%')])
R['r06_carneiros'] = dict(trilha='trilha_frevo_pop', sfx=[('passagem_carro', 1, .2, .5), ('clique_foto', 0, 1.4, .5)], cenas=[
  (3.8, C_titulo('BATE-VOLTA', 'Já foi nos', 'Carneiros?', 180, 'a igrejinha te espera', chip_cor=AZ), 'pe_carneiros', 'center 60%'),
  (4.0, C_numero('DO RECIFE', '110', 'km', 'Praia dos Carneiros', 'aprox. · Tamandaré, PE', AZ, 250), 'pe_carneiros', 'center 30%'),
  (4.4, C_lista('VALE A VIAGEM', ['Água calma e morna', 'Coqueiral e igrejinha', 'Passeio de catamarã'], VD), 'pe_porto', 'center 50%'),
  (4.6, C_cta('Bora de', 'praia', 200), 'pe_familia_viagem', 'center 50%')])
R['r07_reveillon'] = dict(trilha='trilha_frevo_pop', sfx=[('metal_frevo', 0, .3, .5), ('fogos', 2, .2, .55)], cenas=[
  (3.8, C_titulo('RÉVEILLON', 'Virada em', 'Pernambuco?', 122, 'vá de carro', chip_cor=VM), 'pe_amigos_reveillon', 'center 60%'),
  (4.6, C_lista('SEM ESTRESSE', ['Sem transfer lotado', 'No seu horário', 'Volta quando quiser'], AZ), 'pe_porto', 'center 50%'),
  (5.0, C_cta('Garanta o carro', 'da virada', 170), 'pe_reveillon', 'center 60%')])
R['r08_falta_um_dia'] = dict(trilha='trilha_frevo_pop', sfx=[('fogos', 0, .5, .45), ('chave_carro', 1, .5, .45)], cenas=[
  (3.8, C_numero('CONTAGEM', '1', 'dia', 'para 2027', None, VM, 340), 'pe_reveillon', 'center 60%'),
  (4.4, C_lista('CONFERE AÍ', ['Mala pronta', 'Roteiro feito', 'Carro garantido?'], VD), 'pe_amigos_reveillon', 'center 55%'),
  (5.0, C_cta('Ainda dá tempo', 'chama agora', 160), 'pe_aeroporto', 'center 70%')])
R['r09_feliz_2027'] = dict(trilha='trilha_frevo_pop', sfx=[('fogos', 0, .3, .6), ('fogos', 1, .5, .5), ('metal_frevo', 2, .2, .5)], cenas=[
  (4.4, C_titulo('2027', 'Feliz', 'Ano Novo!', 200, 'muita estrada boa', chip_cor=VD), 'pe_reveillon', 'center 60%'),
  (4.2, C_titulo('OBRIGADO', 'Por cada', 'quilômetro', 170, 'com a gente em 2026', chip_cor=AZ), 'pe_familia_viagem', 'center 50%'),
  (4.6, C_cta('Nos vemos', 'em 2027', 190), 'pe_boaviagem', 'center 65%')])

S = {}   # carrosséis 4:5: slides = (cena, foto, posição); story 9:16 = capa + CTA
def capa(chip_, l1, pal, scr, cor=VM, ps=150): return C_titulo(chip_, l1, pal, ps, scr, chip_cor=cor)
CTA = C_cta('Reserve o seu', 'carro', 170, 'Retirada em Boa Viagem, pertinho do aeroporto.')
S['c01_praias'] = [(capa('FIM DE SEMANA', '3 praias', 'pra ir de carro', 'saindo do Recife', AZ), 'pe_porto', 'center 45%'),
  (C_numero('PARADA 01', '60', 'km', 'Porto de Galinhas', 'aprox. do Recife', VD, 230), 'pe_porto', 'center 50%'),
  (C_numero('PARADA 02', '110', 'km', 'Carneiros', 'aprox. do Recife', AZ, 230), 'pe_carneiros', 'center 50%'),
  (C_numero('PARADA 03', '130', 'km', 'Maragogi', 'aprox. do Recife', VM, 230), 'pe_maragogi', 'center 50%'),
  (CTA, 'pe_pov', 'center 60%')]
S['c02_natal_dicas'] = [(capa('NATAL NA ESTRADA', '4 dicas pra', 'viajar tranquilo', 'salva esse post'), 'pe_familia_viagem', 'center 50%'),
  (capa('DICA 01', 'Saia', 'cedo', 'fuja do trânsito da véspera', AZ, 200), 'pe_pov', 'center 60%'),
  (capa('DICA 02', 'Documentos', 'à mão', 'CNH e documento com foto', VD, 170), 'pe_checklist', 'center 40%'),
  (capa('DICA 03', 'Presentes', 'no porta-malas', 'nada solto no banco', VM, 150), 'pe_natal', 'center 60%'),
  (capa('DICA 04', 'Reserve', 'antes', 'a frota de fim de ano acaba', VE, 200), 'pe_aeroporto', 'center 70%'),
  (CTA, 'pe_boaviagem', 'center 65%')]
S['c03_pos_natal'] = [(capa('PÓS-NATAL', '3 bate-voltas', 'saindo do Recife', 'pra curtir o feriado', AZ, 140), 'pe_familia_viagem', 'center 50%'),
  (capa('BATE-VOLTA 01', 'Ladeiras de', 'Olinda', 'a 20 min do Recife', VM, 190), 'pe_olinda', 'center 60%'),
  (capa('BATE-VOLTA 02', 'Piscinas de', 'Porto', 'cerca de 1 hora', VD, 200), 'pe_porto', 'center 45%'),
  (capa('BATE-VOLTA 03', 'Igrejinha dos', 'Carneiros', 'menos de 2 horas', AZ, 180), 'pe_carneiros', 'center 60%'),
  (CTA, 'pe_pov', 'center 60%')]
S['c04_onde_virada'] = [(capa('RÉVEILLON', 'Onde ver a', 'virada em PE', 'e como chegar', VM, 150), 'pe_reveillon', 'center 60%'),
  (capa('OPÇÃO 01', 'Praia de', 'Boa Viagem', 'fogos na beira-mar', AZ, 170), 'pe_reveillon', 'center 30%'),
  (capa('OPÇÃO 02', 'Festa em', 'Porto de Galinhas', 'vá cedo e volte no seu tempo', VD, 120), 'pe_amigos_reveillon', 'center 60%'),
  (capa('OPÇÃO 03', 'Recife', 'Antigo', 'clima de festa no Marco Zero', VM, 200), 'pe_recife_antigo', 'center 60%'),
  (CTA, 'pe_aeroporto', 'center 70%')]
S['c05_checklist_virada'] = [(capa('ÚLTIMA SEMANA', 'Checklist', 'da virada', 'na estrada', VM, 190), 'pe_amigos_reveillon', 'center 60%'),
  (C_lista('NA MALA', ['Roupa branca', 'Protetor e chapéu', 'Carregador do celular'], AZ), 'pe_checklist', 'center 40%'),
  (C_lista('NO CARRO', ['Tanque cheio na ida', 'Rota e estacionamento', 'Quem dirige na volta'], VD), 'pe_pov', 'center 60%'),
  (C_lista('NA RESERVA', ['Data e horário de retirada', 'Condutor adicional', 'Devolução combinada'], VM), 'pe_aeroporto', 'center 70%'),
  (CTA, 'pe_reveillon', 'center 60%')]
STRI = {'c02_natal_dicas': 'trilha_natal_tropical'}

def slides(nome):
    """Renderiza cada slide 4:5 como imagem (quadro final da animação) e o story 9:16 (capa + CTA, vídeo de 9 s)."""
    import glob
    outs = []
    for i, (fn, ft, pos) in enumerate(S[nome], 1):
        p = Peca('45'); html = montar(p, [(0, 6, fn, (ft, pos))], LEG)
        fr = renderizar(p, html, OUT + f'{nome}_{i}.mp4', 6, [4.6])
        j = sorted(glob.glob(fr + '/*.jpg'))[0]; dst = OUT + f'{nome}_{i}.jpg'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', j, '-q:v', '2', dst], check=True); shutil.rmtree(fr); outs.append(dst)
    c0, cn = S[nome][0], S[nome][-1]
    fazer(f'{nome}_story', None, [(4.6, c0[0], c0[1], c0[2]), (4.6, cn[0], cn[1], cn[2])], STRI.get(nome, 'trilha_frevo_pop'), [], '916', LEG)
    return outs

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'reel':
        n = sys.argv[2]; d = R[n]
        prev = [(k, 2.4) for k in range(len(d['cenas']))] if len(sys.argv) > 3 else None
        print(fazer(n, None, d['cenas'], d['trilha'], d['sfx'], '916', LEG, frames=prev))
    elif m == 'slides':
        print(slides(sys.argv[2]))
    elif m == 'todos':
        for n, d in R.items():
            if not os.path.exists(OUT + f'{n}_916.mp4'): fazer(n, None, d['cenas'], d['trilha'], d['sfx'], '916', LEG)
        for n in S:
            if not os.path.exists(OUT + f'{n}_story_916.mp4'): slides(n)
