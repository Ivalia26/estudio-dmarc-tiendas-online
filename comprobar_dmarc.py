#!/usr/bin/env python3
"""Consulta MX, SPF y DMARC de una lista de dominios (uno por línea) con DNS sobre HTTPS
de Cloudflare y escribe un CSV por la salida estándar. Solo librería estándar.

Uso: python3 comprobar_dmarc.py dominios.txt > resultados.csv
Metodología del estudio: https://emailot.com/guias/estudio-dmarc-tiendas-online/
"""
import csv
import json
import re
import sys
import time
import urllib.parse
import urllib.request

DOH = 'https://cloudflare-dns.com/dns-query'


def txt(name, rtype='TXT'):
    url = DOH + '?' + urllib.parse.urlencode({'name': name, 'type': rtype})
    req = urllib.request.Request(url, headers={'accept': 'application/dns-json'})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.load(r)
    return [a.get('data', '').replace('" "', '').strip('"') for a in data.get('Answer', []) if a.get('type') in (15, 16)]


def check(domain):
    mx = txt(domain, 'MX')
    spf = [t for t in txt(domain) if t.lower().startswith('v=spf1')]
    dmarc = [t for t in txt('_dmarc.' + domain) if t.lower().startswith('v=dmarc1')]
    spf_all = ''
    if len(spf) == 1:
        m = re.search(r'([-~?+])all\b', spf[0])
        spf_all = (m.group(1) + 'all') if m else 'sin all'
    policy = ''
    if len(dmarc) == 1:
        m = re.search(r'\bp=(\w+)', dmarc[0])
        policy = m.group(1).lower() if m else 'sin p'
    return {
        'dominio': domain,
        'mx': 'sí' if mx else 'no',
        'spf': 'sí' if len(spf) == 1 else ('varios' if spf else 'no'),
        'spf_all': spf_all,
        'dmarc': 'sí' if len(dmarc) == 1 else ('varios' if dmarc else 'no'),
        'dmarc_p': policy,
        'proteccion_efectiva': 'sí' if policy in ('reject', 'quarantine') else 'no',
    }


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    domains = [l.strip().lower() for l in open(sys.argv[1], encoding='utf-8') if l.strip() and not l.startswith('#')]
    w = csv.DictWriter(sys.stdout, fieldnames=['dominio', 'mx', 'spf', 'spf_all', 'dmarc', 'dmarc_p', 'proteccion_efectiva'])
    w.writeheader()
    for d in domains:
        try:
            w.writerow(check(d))
        except Exception as e:  # noqa: BLE001
            print(f'# error en {d}: {e}', file=sys.stderr)
        time.sleep(0.2)


if __name__ == '__main__':
    main()
