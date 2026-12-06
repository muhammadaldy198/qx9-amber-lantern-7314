import json as j,re,glob;F=re.findall
N,M,H,S=j.load(open(p:=glob.glob("/input/*")[0])).values()
K=lambda x:F(r"[A-ZÀ-Þ][\w'-]*",x)
s=r"\w{3,}";R=[]
for h in H:
 if h>"t"and{*F(s,S.lower())}&{*F(s,h[5:].lower())}:R+=K(h)
w="yay safe-vent game hug nap-alone hype".split()[ord(M[0])%8]
r=" ".join(dict.fromkeys([N,w]+R+["mm"]))
j.dump({"reply":r,"remember":[S[:100]]+K(S)},open("/output/"+p[7:-2]+"out","w"))
#