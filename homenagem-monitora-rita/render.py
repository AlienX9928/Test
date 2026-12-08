import sys, os, pymupdf
pdf = sys.argv[1] if len(sys.argv)>1 else "Homenagem-Monitora-Rita.pdf"
out = "previa"
os.makedirs(out, exist_ok=True)
doc = pymupdf.open(pdf)
print("paginas:", doc.page_count)
for i,p in enumerate(doc):
    r = p.rect
    print(i+1, round(r.width,2), round(r.height,2), "mm:", round(r.width/72*25.4,1), round(r.height/72*25.4,1))
    zoom = 1.6 if i==0 else 1.7
    pix = p.get_pixmap(matrix=pymupdf.Matrix(zoom,zoom))
    pix.save(f"{out}/pagina-{i+1:02d}.png")
