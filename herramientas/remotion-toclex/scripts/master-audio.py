"""Mastering sencillo: ganancia + limitador con look-ahead sobre picos verdaderos (4x) y techo fijo.
Uso: python master.py entrada.wav salida.wav ganancia_db techo_dbtp
"""
import sys, wave
import numpy as np

src, dst, gain_db, ceil_db = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
w = wave.open(src)
sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64).reshape(-1, ch) / 32768.0
x *= 10 ** (gain_db / 20)

def upsample_peaks(sig, f=4):
    """Pico absoluto por muestra, estimado con sobremuestreo 4x por FFT (aprox. de pico verdadero)."""
    N = len(sig)
    S = np.fft.rfft(sig)
    up = np.fft.irfft(S, N * f) * f
    return np.abs(up).reshape(N, f).max(1)

p = np.max(np.stack([upsample_peaks(x[:, c]) for c in range(ch)]), axis=0)
ceil = 10 ** (ceil_db / 20)
gr = np.minimum(1.0, ceil / np.maximum(p, 1e-12))

L = int(0.005 * sr)  # 5 ms de anticipación
# mínimo móvil hacia atrás de longitud L+1
from numpy.lib.stride_tricks import sliding_window_view
pad = np.concatenate([np.ones(L), gr])
m = sliding_window_view(pad, L + 1).min(1)
# liberación exponencial (80 ms)
a = np.exp(-1.0 / (0.08 * sr))
m2 = np.empty_like(m)
prev = 1.0
for i in range(len(m)):
    v = 1.0 - (1.0 - prev) * a
    prev = m[i] if m[i] < v else v
    m2[i] = prev
# promedio móvil de longitud L+1 (suaviza el ataque)
cs = np.concatenate([[0], np.cumsum(np.concatenate([np.ones(L), m2]))])
g = (cs[L + 1:] - cs[:-(L + 1)]) / (L + 1)
# retraso de la señal L muestras para que la ganancia llegue antes del pico
xd = np.concatenate([np.zeros((L, ch)), x])[:len(x)]
# compensar: alinear de vuelta quitando el retraso al final (se recorta L muestras de silencio inicial)
y = xd * g[:, None]
y = np.concatenate([y[L:], np.zeros((L, ch))])
# nota: la ganancia g[n] corresponde a la entrada n-L; tras quitar el retraso queda alineada.
print(f"reduccion maxima {20*np.log10(g.min()):.2f} dB; muestras con >0.5 dB de reduccion: {(g < 10**(-0.5/20)).mean()*100:.2f}%")
idx = np.where(g < 10 ** (-1 / 20))[0]
if len(idx):
    ts = np.unique(np.round((idx - L) / sr, 1))
    print("tramos con >1 dB de reduccion (s):", ts[:40])
yp = upsample_peaks(y[:, 0]).max(), upsample_peaks(y[:, 1]).max()
print(f"pico verdadero aprox. salida: {20*np.log10(max(yp)):.2f} dBTP")
out = wave.open(dst, 'wb')
out.setnchannels(ch); out.setsampwidth(2); out.setframerate(sr)
out.writeframes((np.clip(y, -1, 1 - 1 / 32768) * 32767).astype('<i2').tobytes())
out.close()
