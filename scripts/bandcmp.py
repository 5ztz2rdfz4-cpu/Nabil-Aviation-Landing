import sys, numpy as np, soundfile as sf
def bands(p):
    y, sr = sf.read(p); y = y.mean(1) if y.ndim>1 else y
    n=4096; hop=sr  # 1s
    res=[]
    for i in range(0, len(y)-n, hop):
        X=np.abs(np.fft.rfft(y[i:i+n]*np.hanning(n)))**2; f=np.fft.rfftfreq(n,1/sr)
        e=lambda a,b: 10*np.log10(X[(f>=a)&(f<b)].sum()+1e-12)
        res.append((e(400,1600), e(1600,5000), e(20,110), e(5000,16000)))
    return np.array(res)
a=bands(sys.argv[1]); b=bands(sys.argv[2])
print("sec | engine400-1600: raw clean diff | 1.6-5k diff | <110 diff | >5k diff")
for i,(r,c) in enumerate(zip(a,b)):
    print(f"{i:2d} | {r[0]:6.1f} {c[0]:6.1f} {c[0]-r[0]:6.1f} | {c[1]-r[1]:6.1f} | {c[2]-r[2]:6.1f} | {c[3]-r[3]:6.1f}")
