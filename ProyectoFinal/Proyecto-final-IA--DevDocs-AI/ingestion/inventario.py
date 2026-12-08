from collections import Counter, defaultdict
from pathlib import Path
from rag import store

collection = store.get_collection()

data = collection.get(
    include=["metadatas", "documents"]
)

tecnologias = Counter()
temas = defaultdict(Counter)

for metadata in data["metadatas"]:
    tecnologia = metadata.get("technology", "Desconocida")
    titulo = metadata.get("title", "Sin título")
    seccion = metadata.get("section", "Sin sección")

    tecnologias[tecnologia] += 1
    temas[tecnologia][(titulo, seccion)] += 1

lineas = [
    "INVENTARIO DE DEVDOCS AI",
    f"Total de chunks indexados: {collection.count()}",
    "",
    "RESUMEN POR TECNOLOGÍA",
    ""
]

for tecnologia, cantidad in tecnologias.most_common():
    lineas.append(f"{tecnologia}: {cantidad} chunks")

for tecnologia, documentos in sorted(temas.items()):
    lineas.append(f"\n{'=' * 60}")
    lineas.append(tecnologia.upper())
    lineas.append("=" * 60)

    for (titulo, seccion), cantidad in sorted(documentos.items()):
        lineas.append(
            f"- {titulo} | {seccion} ({cantidad} chunks)"
        )

resultado = "\n".join(lineas)

Path("inventario.txt").write_text(
    resultado, encoding="utf-8"
)

print(resultado)
print("\nInventario guardado en inventario.txt")