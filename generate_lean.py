"""Translate finite witnesses into explicit Lean list-permutation propositions and a compact LaTeX table."""
from pathlib import Path
from check_tables import check, trans, structure
p=Path(__file__).parent
pem=(p/'Prelude.txt').read_text()
lst=[];tex=[]
for j,(tag,part,cycle) in enumerate(check(),1):
    kind,b,d,S=structure(tag)
    kindn=['all','unit','split'].index(kind)
    suffix=f'{j:02d}'
    tex.append('  '+tag+' / '+str(part)+'\n')
    for k in range(0,len(cycle),21):
        tex.append('    '+' '.join(str(x) for x in cycle[k:k+21])+'\n')
    one=[cycle]
    if part==2:
        for i in range(2):one.append([trans(x,kind,b,d) for x in one[-1]])
    ns=['A'+suffix,'P'+suffix,'Q'+suffix][:len(one)]
    for name,row in zip(ns,one):
        pem+=f'def {name} : List Nat := '+str(row)+'\n'
    decl='test'+suffix
    pem+=f'theorem {decl} : '+('one' if part==1 else 'many')+f' {kindn} {b} {d} '+ ' '.join(ns)+' := by\n'
    pem+='  unfold '+('one' if part==1 else 'many')+' goes\n  decide +kernel\n'
    lst.append('#print axioms '+decl)
    pem+='\n'
(p/'DaisyTables.lean').write_text(pem+'\n'.join(lst)+'\nend DaisyTables\n')
(p/'cycles.txt').write_text(''.join(tex))

