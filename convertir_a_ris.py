import json
with open('top92.json', encoding='utf-8') as f:
    data = json.load(f)
with open('rayyan_92.ris', 'w', encoding='utf-8') as out:
    for w in data['results']:
        out.write("TY  - JOUR\n")
        out.write(f"TI  - {w.get('display_name','')}\n")
        for a in w.get('authorships', []):
            nombre = a.get('author', {}).get('display_name','')
            if nombre:
                out.write(f"AU  - {nombre}\n")
        if w.get('publication_year'):
            out.write(f"PY  - {w['publication_year']}\n")
        if w.get('doi'):
            out.write(f"DO  - {w['doi']}\n")
        fuente = w.get('primary_location', {}).get('source', {})
        if fuente and fuente.get('display_name'):
            out.write(f"JO  - {fuente['display_name']}\n")
        if w.get('abstract_inverted_index'):
            palabras = {}
            for palabra, posiciones in w['abstract_inverted_index'].items():
                for pos in posiciones:
                    palabras[pos] = palabra
            texto = ' '.join([palabras[i] for i in sorted(palabras)])
            out.write(f"AB  - {texto}\n")
        if w.get('id'):
            out.write(f"UR  - {w['id']}\n")
        out.write("ER  - \n\n")
print("Listo! Archivo creado: rayyan_92.ris")


