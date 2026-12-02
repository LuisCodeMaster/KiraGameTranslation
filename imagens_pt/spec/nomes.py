NOMES = {'name000a_name00a': 'Light', 'name001a_name01a': 'Ryuzaki', 'name002a_name02a': 'Misa',
         'name003a_name03a': 'Soichiro', 'name004a_name04a': 'Matsuda', 'name005a_name05a': 'Mogi',
         'name006a_name06a': 'Naomi', 'name007a_name07a': 'Sayu', 'name008a_name08a': 'Aizawa',
         'name009a_name09a': 'Raye', 'name00b_name00b': 'Light', 'name010a_name10a': 'Watari',
         'name011a_name11a': 'Higuchi', 'name012a_name12a': 'Namikawa', 'name013a_name13a': 'Ooi',
         'name014a_name00a': 'Light', 'name015a_name15a': 'Near', 'name016a_name16a': 'Mello',
         'name017a_name17a': 'Mikami', 'name018a_name18a': 'Takada', 'name03b_name03b': 'Chefe',
         'name04b_name04b': 'Matsui', 'name05b_name05b': 'Mochi', 'name06b_name06b': 'Maki',
         'name10b_name10b': 'Wallace'}


def TEXTURAS():
    for arq, nome in NOMES.items():
        yield 'name/%s.png' % arq, [{'caixa': [1, 1, 63, 15], 'texto': nome, 'claro': 1, 'fonte': 'sans_cond', 'tam': 11,
                                       'cor': (248, 248, 248, 255), 'dilata': 1}]
