"""Tables of calibrazione_19dic.md: the quick comparison with the published and with the calibrated l_A target.

Usage:  python tabelle_calibrazione.py <folder with the JSON files> > tables.md
Files read (made by quick.py, quick_clock.py and ../lensing_ufficiale/controllo_rapido_stellare.py, each once as
published and once through quick_calibrato.py or with the default calibrated target):
  quick_pub.json  quick_cal.json  clock_pub.json  clock_cal.json
  controllo_rapido_pubblicato.json  controllo_rapido_calibrato.json   (optional: clock tables through CLASS)"""
import os, sys, json

D = sys.argv[1].rstrip('/') + '/'
SN = ['pantheon', 'union3', 'dovekie', 'desy5']
NAME = dict(pantheon='Pantheon+', union3='Union3', dovekie='DES-Dovekie', desy5='DESY5')


def it(v, sign=True, nd=2):
    s = ('%+.*f' if sign else '%.*f') % (nd, v)
    return s.replace('-', '−').replace('.', ',')


def load(name):
    return json.load(open(D + name)) if os.path.exists(D + name) else None


pub, cal = load('quick_pub.json'), load('quick_cal.json')
P = {(r['sn'], r['model']): r for r in pub}; C = {(r['sn'], r['model']): r for r in cal}
d = lambda T, s, m: T[(s, m)]['chi2'] - T[(s, 'LCDM')]['chi2']

print('## A. Forme del pozzo e campioni di supernovae (tabella 4 della v1.8)\n')
print('Δχ² rispetto a ΛCDM, orologio stellare, confronto rapido: valore calibrato (fra parentesi quello pubblicato).\n')
print('| Variante | ' + ' | '.join(NAME[s] for s in SN) + ' |\n| --- | --- | --- | --- | --- |')
print('| χ² di ΛCDM | ' + ' | '.join('%s (%s)' % (it(C[(s, 'LCDM')]['chi2'], False), it(P[(s, 'LCDM')]['chi2'], False)) for s in SN) + ' |')
for m, lab in (('w0wa', 'w0wa (2 parametri in più)'),
               ('cum', 'Pozzo sulla massa accumulata, non diluito (forma dell\'articolo)'),
               ('prop', 'Pozzo proporzionale allo spazio creato'), ('const', 'Pozzo costante'),
               ('cumdil', 'Pozzo diluito come la materia (assorbimento fisso per unità di massa)'),
               ('solo', 'Solo sorgente, senza pozzo'),
               ('cum_free', 'Forma dell\'articolo, senza togliere energia alla materia')):
    print('| %s | ' % lab + ' | '.join('%s (%s)' % (it(d(C, s, m)), it(d(P, s, m))) for s in SN) + ' |')

print('\nParametri di ΛCDM e del modello con Pantheon+ (materia iniziale ω_m, H0):\n')
print('| | ω_m pubblicato | ω_m calibrato | H0 pubblicato | H0 calibrato |\n| --- | --- | --- | --- | --- |')
for m, lab in (('LCDM', 'ΛCDM'), ('w0wa', 'w0wa'), ('cum', 'Modello (forma dell\'articolo)')):
    p, c = P[('pantheon', m)], C[('pantheon', m)]
    print('| %s | %s | %s | %s | %s |' % (lab, it(p['p'][0], False, 4), it(c['p'][0], False, 4), it(100 * p['h'], False, 2), it(100 * c['h'], False, 2)))

print('\n## B. Quanto si perde se il minimizzatore non si muove (tabella 5)\n')
print('Quanto cala il vantaggio su ΛCDM (in χ²) se ogni modello, ΛCDM compresa, resta al minimo di Pantheon+ invece di '
      'essere minimizzato sul campione giusto: calibrato (pubblicato).\n')
print('| Modello | Union3 | DES-Dovekie | DESY5 |\n| --- | --- | --- | --- |')
loss = lambda T, s, m: (T[(s, m)]['chi2_at_pantheon_optimum'] - T[(s, m)]['chi2']) \
    - (T[(s, 'LCDM')]['chi2_at_pantheon_optimum'] - T[(s, 'LCDM')]['chi2'])
for m, lab in (('w0wa', 'w0wa'), ('cum', 'Modello (forma dell\'articolo)')):
    print('| %s | ' % lab + ' | '.join('%s (%s)' % (it(loss(C, s, m), False), it(loss(P, s, m), False)) for s in SN[1:]) + ' |')

kp, kc = load('clock_pub.json'), load('clock_cal.json')
if kp and kc:
    print('\n## C. Quando deve cadere il picco dell\'orologio (tabella 6)\n')
    print('Δχ² rispetto a ΛCDM con il picco del tasso di eventi spostato: calibrato (pubblicato).\n')
    print('| Redshift del picco | Pantheon+ | Union3 | DES-Dovekie |\n| --- | --- | --- | --- |')
    for pb in sorted({r['pb'] for r in kc}):
        row = []
        for s in SN[:3]:
            a = [r for r in kc if r['pb'] == pb and r['sn'] == s][0]; b = [r for r in kp if r['pb'] == pb and r['sn'] == s][0]
            row.append('%s (%s)' % (it(a['chi2'] - C[(s, 'LCDM')]['chi2']), it(b['chi2'] - P[(s, 'LCDM')]['chi2'])))
        z = [r for r in kc if r['pb'] == pb][0]['z_peak_comoving']
        print('| %s%s | ' % (it(z, False), ' (formazione stellare osservata)' if pb == 2.9 else '') + ' | '.join(row) + ' |')

print('\n## D. Futuro dell\'espansione secondo la forma del pozzo (tabella 7, Pantheon+)\n')
print('| Forma del pozzo | L\'espansione si ferma: calibrato (pubblicato) | Collasso: calibrato (pubblicato) |\n| --- | --- | --- |')
g = lambda v: 'mai (entro 250 miliardi di anni)' if v is None else 'fra %.0f miliardi di anni' % v
for m, lab in (('cum', 'Massa accumulata, non diluito (articolo)'), ('const', 'Costante'),
               ('prop', 'Proporzionale allo spazio creato'), ('cumdil', 'Diluito come la materia')):
    a, b = C[('pantheon', m)]['future'], P[('pantheon', m)]['future']
    print('| %s | %s (%s) | %s (%s) |' % (lab, g(a['t_turn_Gyr']), g(b['t_turn_Gyr']), g(a['t_crunch_Gyr']).replace('mai (entro 250 miliardi di anni)', 'no'),
                                          g(b['t_crunch_Gyr']).replace('mai (entro 250 miliardi di anni)', 'no')))

rp, rc = load('controllo_rapido_pubblicato.json'), load('controllo_rapido_calibrato.json')
if rp and rc:
    print('\n## E. Le tabelle dell\'orologio attraverso CLASS modificato (controllo_rapido_stellare.py)\n')
    print('Stessi dati del confronto rapido, ma con l\'espansione calcolata dal CLASS modificato dell\'analisi finale e '
          'l\'orologio letto da una tabella. Δχ² rispetto a ΛCDM: calibrato (con il valore pubblicato di l_A).\n')
    print('| Modello | ' + ' | '.join(NAME[s] for s in SN) + ' |\n| --- | --- | --- | --- | --- |')
    for key, lab in (('w0wa', 'w0wa'), ('cum', 'Orologio stellare, codice rapido (fit3.py)')):
        print('| %s | ' % lab + ' | '.join('%s (%s)' % (it(rc['fluid']['%s_%s' % (key, s)][0] - rc['fluid']['LCDM_' + s][0]),
                                                         it(rp['fluid']['%s_%s' % (key, s)][0] - rp['fluid']['LCDM_' + s][0])) for s in SN) + ' |')
    for ck, lab in (('clock_stellare.dat', 'Orologio stellare, tabella in CLASS'), ('clock_fine.dat', 'Orologio emergente, tabella in CLASS')):
        print('| %s | ' % lab + ' | '.join('%s (%s)' % (it(rc['clocks'][ck]['fits'][s]['chi2'] - rc['fluid']['LCDM_' + s][0]),
                                                         it(rp['clocks'][ck]['fits'][s]['chi2'] - rp['fluid']['LCDM_' + s][0])) for s in SN) + ' |')
    print('\nPunto di minimo con Pantheon+ (calibrato) e angolo acustico calcolato da CLASS in quel punto '
          '(al minimo dell\'analisi finale con l\'orologio emergente vale 1,04187):\n')
    print('| Orologio | ω_m iniziale | ω_b | ln α | ln γ | H0 | Ω_m oggi | 100 θ_s (CLASS) |\n| --- | --- | --- | --- | --- | --- | --- | --- |')
    for ck, lab in (('clock_stellare.dat', 'Stellare'), ('clock_fine.dat', 'Emergente')):
        f = rc['clocks'][ck]['fits']['pantheon']
        print('| %s | %s | %s | %s | %s | %s | %s | %s |' % (lab, it(f['p'][0], False, 5), it(f['p'][1], False, 5), it(f['p'][2], True, 4), it(f['p'][3], True, 4),
                                                         it(f['H0'], False), it(f['Omega_m'], False, 4), it(f['theta_s_100'], False, 5) if f.get('theta_s_100') else 'n/d'))
