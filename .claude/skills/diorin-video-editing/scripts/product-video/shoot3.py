# only the 3 products Parth moved to 3 Final\Reshoot (24 Dec 2026); same look as shoot_pdf.py
import re
s=open('shoot_pdf.py',encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("O=[15,49,66,70,71,73,75,21,22,30,23,43,44]","O=[23,43,44]")
r("C={n:sv(","C={n:sv(")
r(" (Gajalakshmi, number 1)"," (Gajalakshmi)")
r("Diorin: 13 mangalsutras to shoot","Diorin: 3 mangalsutras to shoot again")
r("6 clips for each product, 78 clips in total.","6 clips for each product, 18 clips in total.")
i=s.index("<h2>New shoot: 7 products</h2>");j=s.index("</section>",i)
s=s[:i]+'''<p style="font-size:11.5pt">We already made videos of these, but the clips are not good enough.</p><div class="g g3">{gr(O,1)}</div></section>'''+s[j+len("</section>"):]
r(".s{{display:grid",".g3{{grid-template-columns:repeat(3,1fr)!important}}.s{{display:grid")
r("'shoot.html'","'shoot3.html'")
exec(compile(s,'shoot3','exec'))
