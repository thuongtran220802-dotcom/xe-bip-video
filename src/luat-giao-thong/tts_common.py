from voice import words
V={'co':(2,1.18,0),'teo':(8,1.15,2.5),'nu':(1,1.05,1),'xe':(7,1.05,0)}
N=dict(zip('một hai ba bốn năm sáu bảy tám chín mười'.split(),range(1,11)))
def nz(x):
    x=' '.join(words(x))
    for a,b in (('hai mươi hai','22'),('hai mươi bốn','24'),('mười hai','12'),('hai trăm','200')):x=x.replace(a,b)
    return ' '.join(str(N.get(w,w)) for w in x.split()).replace('tý','tí')
