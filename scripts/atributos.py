"""Modelos (marca + linha/código) e atributos para os filtros do radar."""
import re, collections

MARCA = {'asus': 'ASUS', 'gigabyte': 'Gigabyte', 'aorus': 'Gigabyte', 'msi': 'MSI', 'asrock': 'ASRock', 'biostar': 'Biostar', 'mancer': 'Mancer',
         'husky': 'Husky', 'maxsun': 'Maxsun', 'pcware': 'PCWare', 'afox': 'Afox', 'bluecase': 'Bluecase', 'duex': 'Duex', 'galax': 'Galax',
         'zotac': 'Zotac', 'pny': 'PNY', 'palit': 'Palit', 'gainward': 'Gainward', 'inno3d': 'Inno3D', 'sapphire': 'Sapphire',
         'powercolor': 'PowerColor', 'xfx': 'XFX', 'lg': 'LG', 'samsung': 'Samsung', 'aoc': 'AOC', 'acer': 'Acer', 'philips': 'Philips',
         'dell': 'Dell', 'benq': 'BenQ', 'lenovo': 'Lenovo', 'hq': 'HQ', 'pichau': 'Pichau', 'redragon': 'Redragon', 'superframe': 'SuperFrame',
         'ninja': 'Ninja', 'tcl': 'TCL', 'koorui': 'Koorui', 'kbm': 'KBM', 'gamemax': 'Gamemax', 'xiaomi': 'Xiaomi', 'thermaltake': 'Thermaltake',
         'cooler master': 'Cooler Master', 'corsair': 'Corsair', 'xpg': 'XPG', 'adata': 'XPG', 'kingston': 'Kingston', 'fury': 'Kingston',
         'crucial': 'Crucial', 'wd': 'WD', 'western digital': 'WD', 'sandisk': 'SanDisk', 'lexar': 'Lexar', 'netac': 'Netac',
         'patriot': 'Patriot', 'teamgroup': 'TeamGroup', 't-force': 'TeamGroup', 'tforce': 'TeamGroup', 'hiksemi': 'Hiksemi',
         'kootion': 'Kootion', 'rise mode': 'Rise Mode', 'mach1': 'Mach1', 'pcyes': 'PCYes', 'fortrek': 'Fortrek', 'deepcool': 'DeepCool',
         'lian li': 'Lian Li', 'montech': 'Montech', 'nzxt': 'NZXT', 'arctic': 'Arctic', 'kalkan': 'Kalkan', 'g-storm': 'G-Storm',
         'thermalright': 'Thermalright', 'jonsbo': 'Jonsbo', 'tgt': 'TGT', 'hyperx': 'HyperX', 'seasonic': 'Seasonic',
         'super flower': 'Super Flower', 'one power': 'One Power', 'cougar': 'Cougar', 'oex': 'OEX', 'colorful': 'Colorful',
         'sk hynix': 'SK Hynix', 'hynix': 'SK Hynix', 'gskill': 'G.Skill', 'g.skill': 'G.Skill', 'geil': 'GeIL', 'mymax': 'MyMax',
         'winmemory': 'Winmemory', 'aigo': 'Aigo', 'phanteks': 'Phanteks', 'acegeek': 'Acegeek', 'fsp': 'FSP', 'zalman': 'Zalman',
         'thunderx3': 'ThunderX3', 'dt3': 'DT3', 'draxen': 'Draxen', 'xt racer': 'XT Racer', 'fox racer': 'Fox Racer',
         'dr. office': 'Dr. Office', 'luvinco': 'Luvinco', 'mtek': 'Mtek', 'sharkoon': 'Sharkoon', 'segotep': 'Segotep', 'valecom': 'Valecom',
         'philco': 'Philco', 'hisense': 'Hisense', 'semp': 'Semp', 'toshiba': 'Toshiba', 'aiwa': 'Aiwa', 'sony': 'Sony', 'mibao': 'Mibao',
         'ktrok': 'Ktrok', 'superpc': 'SuperPC',
         'spectrum': 'Spectrum', 'up gamer': 'Up Gamer', 'kllisre': 'Kllisre', 'gmog': 'GMOG',
         'phillips': 'Philips', 'haiz': 'Haiz', 'gamdias': 'Gamdias', 'arzopa': 'Arzopa', 'aitefeir': 'AiteFeir', 'movespeed': 'Movespeed',
         'obsid': 'Obsid', 'colorfire': 'Colorful', 'alienware': 'Alienware', 'darkplayer': 'Darkplayer', 'ioway': 'Ioway', 'fanxiang': 'Fanxiang',
         'alphec': 'Alphec', 'be quiet': 'be quiet!', 'jginyue': 'Jginyue', 'soyo': 'Soyo', 'concórdia': 'Concórdia', 'concordia': 'Concórdia',
         'silicon power': 'Silicon Power', 'inland': 'Inland', 'odyssey': 'Samsung', 'evnia': 'Philips', 'machenike': 'Machenike', 'teamgroup': 'TeamGroup',
         'gbt': 'GBT', 'macrovip': 'Macrovip', 'synex': 'Synex', 'next-bit': 'Next-Bit', 'puskill': 'Puskill', 'cusu': 'CUSU', 'memtech': 'Memtech',
         'juhor': 'Juhor', 'kingfast': 'Kingfast', 'ceamere': 'CeaMere', 'keepdata': 'KeepData', 'gudga': 'Gudga'}
_MK = sorted(MARCA, key=len, reverse=True)


def marca(t):
    t = t.lower()
    best = None
    for m in _MK:
        r = re.search(r'(^|[^a-z])' + re.escape(m) + r'($|[^a-z])', t)
        if r and (best is None or r.start() < best[0]):
            best = (r.start(), m)
    return MARCA[best[1]] if best else None


NOISE = re.compile(r'^(\d+(hz|gb|tb|mb|mhz|w|ms|mm|p|cm|v|pol|x|k|th|nd|rd|st)|ddr\d|pcie\d?|gen\d|m2|nvme|am\d|matx|atx|usb\d*|hdmi\d*|dp\d*|wifi\d*|rgb|4k|2k|8k|1080p|1440p|2160p|80plus|x3d|rev\d+|v\d|pci|sata\d*|cl\d+|hdr\d+|fhd|qhd|uhd|ips|va|tn|oled|e\d|ax\d+|bt\d|ac\d+|r\d|\d+w\d+|\d+x\d+gb|\d+x\d+|dci-?p3|\d+r|pc\d+|c\d\d|ps\d|ntsc|srgb|\d+mt|\d+gbps|\d+mbs|gddr\d+|\d+bits?|x\d|g\d+x?|a\d{3}|b\d{3}|x\d{3}|lga\d+|\d+pin|\d+v|\d{3,4}w)$')


def _codigo(t, m):
    for x in re.findall(r'[a-z0-9][a-z0-9\-]*[a-z0-9]', t.lower()):
        y = x.replace('-', '')
        if len(y) >= 3 and len(re.findall(r'\d', y)) >= 2 and re.search(r'[a-z]', y) and not NOISE.match(y) and y != (m or '').lower().replace(' ', ''):
            return re.sub(r'^(FHD|QHD|UHD)(?=\d)','',x.upper())
    return None


_SER_MB = [('rog strix', 'ROG Strix'), ('strix', 'ROG Strix'), ('tuf', 'TUF Gaming'), ('prime', 'Prime'), ('aorus elite', 'Aorus Elite'),
           ('aorus', 'Aorus'), ('gaming x', 'Gaming X'), ('ds3h', 'DS3H'), ('tomahawk', 'Tomahawk'), ('mortar', 'Mortar'),
           ('gaming plus', 'Gaming Plus'), ('steel legend', 'Steel Legend'), ('phantom', 'Phantom Gaming'), ('pg lightning', 'PG Lightning'),
           ('lightning', 'PG Lightning'), ('hdv', 'HDV'), ('eagle', 'Eagle'), ('ultra durable', 'Ultra Durable'), ('nexus', 'Nexus'),
           ('challenger', 'Challenger'), ('terminator', 'Terminator'), ('force', 'Force'), ('ayw', 'AYW'), ('pro', 'PRO')]
_SER_RAM = [('fury beast', 'Fury Beast'), ('beast fury', 'Fury Beast'), ('blitz s', 'Blitz S'), ('blitz', 'Blitz'), ('anubis', 'Anubis'), ('killblade', 'Killblade'), ('fury renegade', 'Fury Renegade'), ('vengeance', 'Vengeance'), ('dominator', 'Dominator'),
            ('lancer', 'Lancer'), ('spectrix', 'Spectrix'), ('gammix', 'Gammix'), ('delta', 'Delta'), ('vulcan', 'Vulcan'),
            ('ripjaws', 'Ripjaws'), ('trident', 'Trident Z'), ('flare', 'Flare X5'), ('pro', 'Pro'), ('viper', 'Viper'),
            ('elite', 'Elite'), ('ballistix', 'Ballistix'), ('value', 'Value'), ('ares', 'Ares'), ('hiker', 'Hiker')]


def chipset(t):
    m = re.search(r'\b([abhxz]\d{3}e?)(m)?', t.lower())
    return m.group(1).upper() if m else None


_STOP = set('gamer gaming de da do para com sem fio preto preta branco branca cinza rgb argb led tela pol polegadas ergonomica ergonômica escritorio escritório reclinavel reclinável giratoria giratória presidente cadeira monitor fonte memoria memória ssd water cooler teclado mecanico mecânico magnetico magnético switch nvme m2 m.2 pcie gen3 gen4 ddr4 ddr5 kit novo nova original lacrado full hd quad hd ultra uhd fhd qhd ips va oled hz e o a com, -'.split())


def _palavras(t, mk):
    """Primeiras palavras do nome do modelo depois da marca."""
    i = t.find(mk.lower()) if mk else -1
    rest = t[i + len(mk):] if i >= 0 else t
    out = []
    for w in re.findall(r"[a-z0-9][a-z0-9\-\.]*", rest):
        if w in _STOP or w in ('tb','gb','hdmi','phillips','philips','ms','mbs','fhd','qhd','uhd','ips','gamer','monitor','ssd','nvme') or re.fullmatch(r'\d+(gb|tb|w|mhz|hz|mm|cm|kg|v)?|\d+[.,]?\d*ms', w): 
            if out: break
            continue
        out.append(w)
        if len(out) == 2: break
    return ' '.join(x.upper() if re.search(r'\d', x) else x.capitalize() for x in out) or None


def modelo(produto, titulo):
    """Nome do modelo pra um post de produto-grupo ('mais barata/o'), ou None."""
    grupo = 'mais bar' in produto or produto in ('Teclado magnético',)
    t = titulo.lower()
    if produto.startswith('Placa-mãe'):
        mk = marca(t); c = chipset(t)
        if not mk or not c: return None
        s = next((n for k, n in _SER_MB if k in t), None)
        m = 'M' if re.search(c.lower() + r'm', t) else ''
        extra = ' Plus' if s == 'TUF Gaming' and re.search(r'\bplus\b', t) else ''
        v = re.search(c.lower() + r'm?(?:-([a-z]{1,2})\b| ([abekp])\b)', t)
        suf = ('-' + (v.group(1) or v.group(2)).upper()) if v and (v.group(1) or v.group(2)) not in ('ii',) else ''
        wifi = ' WiFi' if re.search(r'wi-?fi|wifi', t) else ''
        return f'Placa-mãe {mk} {s + " " if s else ""}{c}{m}{suf}{extra}{wifi}'
    if not grupo: return None
    mk = marca(t)
    if not mk: return None
    if produto.startswith('Memória'):
        g = re.search(r'(ddr[45])', t); cap = re.search(r'\b(8|16|32|64)\s?gb\b', t)
        if not g or not cap: return None
        s = next((n for k, n in _SER_RAM if re.search(r'\b' + k + r'\b', t)), None)
        f = re.search(r'\b(2666|3000|3200|3600|4800|5200|5600|6000|6400|6800|7200)(?:\s?mhz|mt/?s)?\b', t)
        rgb = ' RGB' if 'rgb' in t else ''
        return f'Memória {mk} {s + " " if s else ""}{g.group(1).upper()} {cap.group(1)}GB' + (f' {f.group(1)}MHz' if f else '') + rgb
    if produto.startswith('SSD'):
        cap = re.search(r'\b(\d+)\s?(gb|tb)\b', produto.lower())
        cod = _codigo(t, mk)
        if not cod:
            m2 = re.search(r'\b(?=[a-z]*\d)(?=\d*[a-z])[a-z0-9]{2,8}\b', t[t.find(mk.lower()) + len(mk):] if mk.lower() in t else t)
            cod = m2.group(0).upper() if m2 and not NOISE.match(m2.group(0)) else _palavras(t, mk)
        cod = cod or ''
        if cod and re.match(r'(?i)^(mb\b|mbs\b|gen\b|ssd\b|nvme\b|pcie\b|m\.?2\b|oem\b|pro gamer)', cod): cod = ''
        return (f'SSD {mk} {cod}'.rstrip() + (f' {cap.group(1)}{cap.group(2).upper()}' if cap else '')).replace('  ',' ')
    cod0 = _codigo(t, mk)
    cod = cod0 or _palavras(t, mk)
    if not cod: return None
    if produto.startswith('Monitor'):
        if not cod0:
            sz = re.search(r'\b(2[1-9]|3[0-4])(?:[\.,]\d)?\s?(?:"|”|pol|polegadas|\'\'| ,|\s(?:fhd|qhd|uhd|full|quad|wqhd|ips|va|curvo|polegadas|gamer|4k|2k|1080|1440))', t)
            if not sz: return None
            cod += f' {sz.group(1)}"'
        return f'Monitor {mk} {cod}'
    if produto.startswith('Fonte'):
        w = re.search(r'(\d{3,4})\s?w', t)
        return f'Fonte {mk} {cod}' + (f' {w.group(1)}W' if w and w.group(1) not in cod else '')
    if produto.startswith('Water cooler'):
        mm = re.search(r'(\d{3})\s?mm', produto)
        return f'Water cooler {mk} {cod}' + (f' {mm.group(1)}mm' if mm and mm.group(1) not in cod else '')
    if produto.startswith('Cadeira'):
        return f'Cadeira {mk} {cod}'
    if produto.startswith('Teclado'):
        return f'Teclado {mk} {cod}'
    return None


def _moda(L):
    L = [x for x in L if x]
    return collections.Counter(L).most_common(1)[0][0] if L else None


def _faixa(v, faixas):
    for lim, lab in faixas:
        if v <= lim: return lab
    return faixas[-1][1]


def attrs(cat, produto, titulos):
    """Atributos (para os filtros) a partir do nome e dos títulos dos posts do produto."""
    T = [t.lower() for t in titulos]
    p = produto.lower()
    A = {}
    mk = marca(produto) or _moda([marca(t) for t in T]) if 'mais bar' not in produto else marca(produto)
    if cat == 'Placas-mãe':
        A['Chipset'] = chipset(produto) or _moda([chipset(t) for t in T])
        c = (A['Chipset'] or '')
        A['Plataforma'] = 'AM4' if c[:1] in 'ABX' and c[1:2] in '345' else 'AM5' if c[:1] in 'ABX' and c[1:2] in '68' else 'Intel' if c else None
        A['Tamanho'] = _moda(['Mini-ITX' if re.search(r'\bitx\b', t) else 'mATX' if re.search(r'matx|micro.?atx|' + c.lower() + r'm\b', t) else 'ATX' if re.search(r'\batx\b', t) else None for t in T])
        A['Memória'] = _moda([('DDR5' if 'ddr5' in t else 'DDR4' if 'ddr4' in t else None) for t in T]) or ('DDR4' if A['Plataforma'] == 'AM4' else 'DDR5' if A['Plataforma'] == 'AM5' else None)
        if 'mais bar' not in produto:
            A['Wi-Fi'] = 'Com Wi-Fi' if sum(1 for t in T if re.search(r'wi-?fi|wifi', t)) * 2 >= len(T) else 'Sem Wi-Fi'
            A['Marca'] = marca(produto)
    elif cat == 'Memória RAM':
        A['Tipo'] = 'DDR5' if 'ddr5' in p else 'DDR4' if 'ddr4' in p else _moda([('DDR5' if 'ddr5' in t else 'DDR4' if 'ddr4' in t else None) for t in T])
        cap = re.search(r'(\d+)gb', p)
        A['Capacidade'] = (cap.group(1) + 'GB') if cap else None
        if 'mais bar' not in produto:
            f = re.search(r'(\d{4})mhz', p)
            A['Frequência'] = (f.group(1) + ' MHz') if f else _moda([(lambda m: m.group(1) + ' MHz' if m else None)(re.search(r'\b(2666|3000|3200|3600|4800|5200|5600|6000|6400|6800|7200)\b', t)) for t in T])
            A['Formato'] = 'Kit 2 pentes' if sum(1 for t in T if re.search(r'2\s?x\s?\d|kit|dual', t)) * 2 > len(T) else '1 pente'
            A['RGB'] = 'Com RGB' if sum(1 for t in T if 'rgb' in t) * 2 > len(T) else 'Sem RGB'
            A['Marca'] = marca(produto)
    elif cat == 'Monitores':
        sz = re.search(r'(\d{2})"', produto)
        def _sz(s):
            m = re.search(r'\b(2[1-9]|3[0-4]|4[0-9])(?:[\.,]\d)?\s?(?:"|”|pol|polegadas|\'\')', s)
            return int(m.group(1)) if m else None
        szv = int(sz.group(1)) if sz else _moda([_sz(t) for t in T])
        if not szv and 'mais bar' not in produto:
            cm = re.search(r'(?<!\d)(2[1-9]|3[0-4])(?!\d{2})', produto.split(' ', 2)[-1])
            szv = int(cm.group(1)) if cm else None
        if szv: szv = {23: 24, 31: 32}.get(szv, szv); A['Tamanho'] = f'{szv}"'
        res = lambda s: '4K' if re.search(r'4k|uhd|3840|2160', s) else 'QHD' if re.search(r'qhd|quad hd|wqhd|\b2k\b|1440|2560|3440', s) else 'Full HD' if re.search(r'full ?hd|fhd|1080|1920', s) else None
        A['Resolução'] = res(p) or _moda([res(t) for t in T])
        if (szv or 0) >= 34 or re.search(r'34"|uw|ultrawide', p) or sum(1 for t in T if re.search(r'ultrawide|ultra wide|21:9|3440', t)) * 2 > len(T):
            A['Formato'] = 'Ultrawide'
        else:
            A['Formato'] = 'Normal (16:9)'
        hz = _moda([(lambda m: int(m.group(1)) if m else None)(re.search(r'(\d{2,3})\s?hz', t)) for t in T])
        if hz: A['Taxa'] = _faixa(hz, [(100, 'Até 100Hz'), (180, '144–180Hz'), (240, '200–240Hz'), (999, '280Hz+')])
        pan = lambda s: 'OLED' if 'oled' in s else 'Mini LED' if re.search(r'mini ?led', s) else 'IPS' if 'ips' in s else 'VA' if re.search(r'\bva\b', s) else 'TN' if re.search(r'\btn\b', s) else None
        A['Painel'] = pan(p) or _moda([pan(t) for t in T])
        if 'mais bar' not in produto: A['Marca'] = mk
    elif cat == 'SSD':
        cap = re.search(r'(\d+)\s?(gb|tb)', p) or None
        A['Capacidade'] = (cap.group(1) + cap.group(2).upper()) if cap else None
        g = _moda([('Gen5' if re.search(r'gen ?5|pcie 5', t) else 'Gen4' if re.search(r'gen ?4|pcie 4', t) else 'Gen3' if re.search(r'gen ?3|pcie 3', t) else None) for t in T])
        A['Interface'] = 'NVMe ' + g if g else 'NVMe'
        if 'mais bar' not in produto:
            A['Dissipador'] = 'Com dissipador' if sum(1 for t in T if re.search(r'dissipador|heatsink', t)) * 2 > len(T) else 'Sem dissipador'
            A['Marca'] = mk
    elif cat == 'Fontes':
        w = re.search(r'(\d{3,4})w', p) or None
        wv = int(w.group(1)) if w else _moda([(lambda m: int(m.group(1)) if m else None)(re.search(r'(\d{3,4})\s?w\b', t)) for t in T])
        if wv: A['Potência'] = _faixa(wv, [(550, 'Até 550W'), (650, '600–650W'), (750, '700–750W'), (850, '800–850W'), (9999, '1000W+')])
        cert = lambda s: 'Platinum' if 'platinum' in s else 'Gold' if 'gold' in s else 'Bronze' if 'bronze' in s else 'White' if re.search(r'white|80 ?plus(?! (bronze|gold|platinum))', s) else None
        A['Certificação'] = cert(p) or _moda([cert(t) for t in T])
        if 'mais bar' not in produto:
            A['Modular'] = _moda([('Full modular' if re.search(r'full ?modular|totalmente modular', t) else 'Semi-modular' if re.search(r'semi', t) else 'Modular' if 'modular' in t else 'Não modular') for t in T])
            A['Marca'] = mk
    elif cat == 'Placas de vídeo':
        A['GPU'] = 'NVIDIA' if p.startswith('rtx') else 'AMD' if p.startswith('rx') else 'Intel'
        A['Geração'] = 'RTX 50' if p.startswith('rtx 50') else 'RTX 40' if p.startswith('rtx 40') else 'RX 9000' if p.startswith('rx 9') else 'RX 7000' if p.startswith('rx 7') else None
        v = re.search(r'(\d+)gb', p)
        vram = int(v.group(1)) if v else {'rtx 5050': 8, 'rtx 5060': 8, 'rtx 5070': 12, 'rtx 5070 ti': 16, 'rtx 5080': 16, 'rtx 5090': 32, 'rx 7600': 8, 'rx 9050': 8, 'rx 9070': 16, 'rx 9070 gre': 12, 'rx 9070 xt': 16}.get(p)
        if vram: A['VRAM'] = f'{vram}GB'
    elif cat == 'Processadores':
        m = re.search(r'ryzen (\d) (\d)(\d{3})(\w*)', p)
        if m:
            A['Plataforma'] = 'AM4' if m.group(2) == '5' else 'AM5'
            A['Linha'] = 'Ryzen ' + m.group(1)
            suf = m.group(4)
            A['Tipo'] = '3D V-Cache (X3D)' if 'x3d' in suf else 'Com vídeo (G)' if suf.startswith('g') else 'Sem vídeo' if (m.group(2) == '5' and suf != 'g') or suf.startswith('f') else 'Normal'
    elif cat == 'Coolers':
        A['Tipo'] = 'Water cooler' if p.startswith('water') else 'Air cooler'
        mm = re.search(r'\b(120|240|280|360|420)(?:mm)?\b', p)
        if mm: A['Radiador'] = mm.group(1) + 'mm'
        if 'mais bar' not in produto: A['Marca'] = mk
    elif cat == 'Gabinetes':
        A['Marca'] = mk
        A['Tamanho'] = _moda([('Mid Tower' if re.search(r'mid.?tower', t) else 'Full Tower' if re.search(r'full.?tower', t) else 'Mini Tower' if re.search(r'mini.?tower|matx|micro', t) else None) for t in T])
        A['Lateral'] = 'Vidro' if sum(1 for t in T if re.search(r'vidro|temperado|panor', t)) * 2 >= len(T) else None
    elif cat == 'Cadeiras':
        A['Tipo'] = 'Gamer' if 'gamer' in p or sum(1 for t in T if 'gamer' in t) * 2 > len(T) else 'Escritório'
        if 'mais bar' not in produto: A['Marca'] = mk
    elif cat == 'Notebooks':
        g = re.search(r'(rtx|gtx|rx)\s?(\d{4})', p)
        A['Uso'] = 'Gamer' if g else 'Dia a dia'
        A['Placa de vídeo'] = (g.group(1).upper() + ' ' + g.group(2)) if g else 'Integrada'
        c = p.split('·')[1] if '·' in p else ''
        A['Processador'] = ('Ryzen ' + re.search(r'ryzen (\d)', c).group(1)) if re.search(r'ryzen (\d)', c) else \
            ('Intel i' + re.search(r'\bi(\d)\b|\bi(\d)-', c).group(1 if re.search(r'\bi(\d)\b', c) else 2)) if re.search(r'\bi(\d)\b|\bi(\d)-', c) else \
            ('Intel Core ' + re.search(r'core (\d)', c).group(1)) if re.search(r'core (\d)', c) else \
            'Intel N' if re.search(r'intel n\d', c) else 'Apple M' if re.search(r'\bm\d', c) else None
        ram = _moda([(lambda m: int(m.group(1)) if m else None)(re.search(r'\b(4|8|12|16|24|32|64)\s?gb\s*(?:de\s)?(?:ram|ddr|mem|lpddr|,|\s\d)', t)) for t in T])
        if ram: A['RAM'] = f'{ram}GB'
        tela = _moda([(lambda m: m.group(1).replace('.', ',') if m else None)(re.search(r'\b(13[,.]3|14|15[,.]3|15[,.]6|16|17[,.]3)\s?(?:"|”|pol|polegadas|\'\')', t)) for t in T])
        if tela: A['Tela'] = tela + '"'
        A['Marca'] = (produto.split()[1] if len(produto.split()) > 1 else None)
    elif cat == 'TVs':
        m = re.match(r'smart tv (.+?) (\d+)" (\S+) · ?(4k|full hd|hd)? ?(.*)$', p)
        if m:
            A['Tamanho'] = m.group(2) + '"'; A['Resolução'] = {'4k': '4K', 'full hd': 'Full HD', 'hd': 'HD'}.get(m.group(4) or '', None)
            A['Painel'] = re.match(r'smart tv .+ · ?(?:4k|full hd|hd)? ?(.*)$', produto, re.I).group(1) or None
            A['Marca'] = re.match(r'Smart TV (.+?) \d+"', produto).group(1)
    return {k: v for k, v in A.items() if v}


def _cpu(t):
    m = re.search(r'ryzen\s?([3579])\s?-?\s?(\d{4})\s?([a-z]{0,2})\b', t)
    if m: return f'Ryzen {m.group(1)} {m.group(2)}{m.group(3).upper()}'
    m = re.search(r'\b(?:core\s?)?i([3579])[\s-]?(\d{4,5})([a-z]{0,2})\b', t)
    if m: return f'i{m.group(1)}-{m.group(2)}{m.group(3).upper()}'
    m = re.search(r'core\s?(?:ultra\s?)?([3579])\s?(\d{3})([a-z]{0,2})\b', t)
    if m: return f'Core {m.group(1)} {m.group(2)}{m.group(3).upper()}'
    m = re.search(r'\b(n\d{3})\b', t)
    if m: return 'Intel ' + m.group(1).upper()
    m = re.search(r'\b(?:core\s?)?i([3579])\b', t)
    if m: return f'i{m.group(1)}'
    m = re.search(r'\br([3579])\b|ryzen\s?([3579])', t)
    if m: return f'Ryzen {m.group(1) or m.group(2)}'
    return None


def refina(produto, titulo):
    """Separa variantes que têm preço muito diferente (config de notebook, armazenamento, edição especial...)."""
    t = titulo.lower()
    p = produto
    if p.startswith('Notebook'):
        g = re.search(r'rtx\s?(\d{4})', t)
        c = _cpu(t)
        if not c and not g: return p + ' · outras configs'
        return p + ' · ' + ' + '.join(x for x in (c, ('RTX ' + g.group(1)) if g else None) if x)
    if p.startswith(('Celular', 'Smartphone')):
        st = re.search(r'\b(64|128|256|512)\s?gb', t)
        five = ' 5G' if re.search(r'\b5g\b', t) else ''
        return p + f' ·{five} {st.group(1)}GB' if st else p
    if p == 'Controle DualSense (PS5)':
        if re.search(r'edi[cç][aã]o (limitada|especial)|limited|gran turismo|blackpink|astro|god of war|30th|death stranding|fortnite|marvel|spider', t): return p + ' · Edição limitada'
        if not re.search(r'camu|purple|roxo|red|vermelh|azul|blue|green|verde|pink|rosa|cinza|gray|grey|cobalt|sterling|chroma|hyperpop|remix|rhythm', t):
            if re.search(r'preto|black|midnight', t): return p + ' · Preto (Midnight Black)'
            if re.search(r'branco|white', t): return p + ' · Branco'
        return p + ' · Cores especiais'
    if p.startswith('Controle Xbox'):
        if re.search(r'edi[cç][aã]o|ed\.|limitad|especial|25 anos|x25|gears|forza|halo', t): return p + ' · Edição especial'
        return p + ' · Padrão'
    if p.startswith('Microfone Fifine SuperFrame'):
        return p + (' SFM1 (com braço)' if 'sfm1' in t else ' SFM2' if 'sfm2' in t else '')
    if p.startswith('Mouse HyperX Pulsefire Haste'):
        return 'Mouse HyperX Pulsefire Haste 2' + (' sem fio' if re.search(r'sem fio|wireless|bluetooth', t) else ' com fio')
    if p == 'Gabinete Mancer CV450':
        return p + (' (9 fans)' if re.search(r'9 fans|9 coolers|9 ventoinhas', t) else '')
    if p == 'Mouse Redragon King Pro':
        return p + (' 4K' if re.search(r'\b4k\b|4000hz', t) else ' 1K')
    if p == 'PlayStation 5 Slim':
        return p + (' Digital' if 'digital' in t else ' com leitor (disco)' if re.search(r'disk|disco|m[ií]dia f[ií]sica|leitor', t) else '')
    return p
