## 5. Áudio: narração do ElevenLabs, música de domínio público baixa e efeitos sonoros

O áudio do criativo tem três camadas: **a narração do ElevenLabs** (sempre gerada lá, nunca voz de ferramenta de vídeo), **música de fundo de domínio público em volume baixo por baixo da voz** e, quando combinar, efeitos sonoros curtos ligados ao que acontece na tela. A voz manda.

**Música de fundo:**
- **Só domínio público** (ou CC0), na composição e na gravação: música clássica antiga numa gravação com direito protegido não serve. Fontes boas: Musopen (filtro Public Domain), Free Music Archive (filtro Public Domain/CC0), Wikimedia Commons e Internet Archive com selo de domínio público. Nada de música de artista, trilha famosa, "royalty free" com licença própria (Pixabay, YouTube Audio Library) ou CC BY, a não ser que ele libere.
- **Instrumental**, sem voz cantada, com o clima do nicho e do ângulo (calma pra religioso e afetivo, leve e animada pra hobby e presente, mais pulsante pra renda extra). Sem batida forte que brigue com a fala.
- **Baixar:** o workspace não alcança esses sites. Baixe pelo PC dele (shell ou navegador do Claude desktop) numa pasta conectada e traga com `device_stage_files`. Guarde nome da faixa, autor, link e licença.
- **Volume:** a música fica uns 18 a 22 dB abaixo da voz e ainda abaixa mais quando a voz fala (ducking no passo 7), com fade de entrada de 0,5s e de saída de 1,5s. Se for mais curta que o vídeo, repita com crossfade, sem emenda audível. Em VSL, a música fica ainda mais baixa (uns 3 dB abaixo do criativo) e pode trocar de faixa por capítulo, se ele aprovar.
- **Aprovação antes de finalizar (obrigatória):** antes do render final, mande pra ele com SendUserFile o arquivo da música e uma prévia de 15 a 20s com voz + música no volume final, com nome, autor, fonte e licença numa linha. Só finaliza com o ok dele. Se ele recusar, traga 2 ou 3 opções. Se ele aprovar uma música pra leva toda, use nas outras sem perguntar de novo. Se ele não estiver acompanhando, deixe tudo pronto, não finalize e diga que falta a aprovação da música.
- **Modo só editar:** se o vídeo veio sem música, a aprovada entra do mesmo jeito. Se já veio com música mixada, mantenha o áudio original, não empilhe outra e avise na entrega.
- **Riser e impacto no CTA** são efeitos sonoros do `sfx.py` (tipos `riser` e `impact`), opcionais: use quando o tom pedir e tire quando for calmo.

Na mixagem (passo 7), os efeitos ficam a 0,35 em relação à voz (em VSL, 0,28).

`sfx.py <sfx.json> <saida.wav> <duracao>`: tipos `pop` (selo entrando), `tick` (item de lista/chip), `click` (toque da mãozinha), `coin` (moeda), `ding` (fim do contador), `count` (contador rodando), `whoosh` (transição/CTA), `swish` (risco/zoom em degraus), `thump` (impacto da dor), `stamp` (carimbo), `msg` (notificação), `slam`, `riser` (subida até o CTA; passe o tempo do CTA, ele termina ali), `impact` (batida grave quando o CTA entra).
```python
import json, sys
import numpy as np
import soundfile as sf
SR = 48000
rng = np.random.default_rng(7)
def env(n, a=0.003, d=None, curve=6.0):
    t = np.arange(n) / SR; att = np.clip(t / a, 0, 1) if a > 0 else 1
    return att * np.exp(-curve * t / (d or n / SR))
def sine_sweep(f0, f1, dur, curve=6.0):
    n = int(dur * SR); f = np.geomspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, dur, curve)
def noise(dur): return rng.standard_normal(int(dur * SR))
def bandpass(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))
def norm(x, peak): return x / (np.max(np.abs(x)) + 1e-9) * peak
def add(a, b):
    n = max(len(a), len(b)); return np.pad(a, (0, n - len(a))) + np.pad(b, (0, n - len(b)))
def S_pop(): return norm(add(sine_sweep(380, 980, 0.11, 7), 0.3 * sine_sweep(760, 1960, 0.08, 9)), 0.42)
def S_tick():
    n = int(0.035 * SR); return norm(np.sin(2 * np.pi * 2600 * np.arange(n) / SR) * env(n, 0.0005, 0.035, 10), 0.22)
def S_click():
    n = int(0.05 * SR); return norm(bandpass(noise(0.05), 1500, 7000) * env(n, 0.0003, 0.05, 14), 0.35)
def S_coin():
    n = int(0.35 * SR); t = np.arange(n) / SR
    return norm((np.sin(2 * np.pi * 2093 * t) + 0.6 * np.sin(2 * np.pi * 3136 * t)) * env(n, 0.001, 0.35, 7), 0.22)
def S_ding():
    n = int(0.9 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 1568 * t) + 0.7 * np.sin(2 * np.pi * 2349 * t) + 0.35 * np.sin(2 * np.pi * 3136 * t)
    return norm(x * env(n, 0.002, 0.9, 5), 0.32)
def S_whoosh(dur=0.38):
    n = int(dur * SR); t = np.linspace(0, 1, n)
    return norm(bandpass(noise(dur), 400, 5000) * np.sin(np.pi * t) ** 2, 0.30)
def S_swish():
    n = int(0.18 * SR); t = np.linspace(0, 1, n)
    return norm(bandpass(noise(0.18), 2000, 9000) * np.sin(np.pi * t), 0.22)
def S_thump():
    x = sine_sweep(140, 45, 0.28, 5); n = int(0.06 * SR); hit = np.zeros_like(x)
    hit[:n] = bandpass(noise(0.06), 200, 3000) * env(n, 0.0005, 0.06, 10)
    return norm(x + 0.5 * hit, 0.55)
def S_stamp(): return norm(add(S_thump(), 0.6 * S_click()), 0.6)
def S_msg():
    return norm(np.concatenate([sine_sweep(880, 900, 0.09, 6), np.zeros(int(0.02 * SR)), sine_sweep(1320, 1340, 0.14, 6)]), 0.28)
def S_count():
    out = np.zeros(int(0.9 * SR)); tk = S_tick() * 0.6
    for k in range(14):
        i = int(0.9 * (1 - (1 - k / 14) ** 2) * SR); out[i:i + len(tk)] += tk[: len(out) - i]
    return out
def S_slam():
    n = int(0.22 * SR); tt = np.arange(n) / SR
    hit = np.sin(2 * np.pi * np.cumsum(70 + 110 * np.exp(-tt / 0.03)) / SR) * np.exp(-tt / 0.08)
    return norm(add(S_whoosh(0.2) * 0.8, np.pad(hit, (int(0.1 * SR), 0))), 0.42)
def S_riser(rd=1.1):
    n = int(rd * SR); tt = np.arange(n) / SR
    r = bandpass(noise(rd), 500, 16000); r = r / (np.abs(r).max() + 1e-9) * (tt / rd) ** 2 * 0.22
    sw = np.sin(2 * np.pi * np.cumsum(300 + 900 * (tt / rd) ** 2) / SR) * (tt / rd) ** 2 * 0.08
    return r + sw
def S_impact():
    n = int(0.6 * SR); tt = np.arange(n) / SR
    imp = np.sin(2 * np.pi * np.cumsum(60 + 80 * np.exp(-tt / 0.05)) / SR) * np.exp(-tt / 0.25) * 0.5
    return imp + bandpass(noise(0.6), 200, 6000) * np.exp(-tt / 0.12) * 0.06
GEN = {"riser": S_riser, "impact": S_impact, "slam": S_slam, "pop": S_pop, "tick": S_tick, "click": S_click, "coin": S_coin, "ding": S_ding, "whoosh": S_whoosh,
       "swish": S_swish, "thump": S_thump, "stamp": S_stamp, "msg": S_msg, "count": S_count}
track = np.zeros(int((float(sys.argv[3]) + 0.05) * SR))
for t, kind in json.load(open(sys.argv[1])):
    s = GEN[kind]()
    if kind == "whoosh": t -= 0.15
    if kind == "riser": t -= 1.1
    i = max(0, int(t * SR)); j = min(len(track), i + len(s)); track[i:j] += s[: j - i]
track = np.tanh(track * 1.1) / 1.1
sf.write(sys.argv[2], np.stack([track, track], axis=1).astype(np.float32), SR)
```
Gere só os sons dos efeitos que o criativo realmente tem (pode haver criativo quase sem efeito sonoro), com no máximo um som por ação visível. Nunca deixe dois sons fortes no mesmo instante, a não ser impacto + som de transição.
