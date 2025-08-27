import fitz  # PyMuPDF

# PDF dosyasının yolu
pdf_path = r"C:\Users\zelha\Downloads\35345726544_Ogrenci.pdf"

# PDF'i aç
doc = fitz.open(pdf_path)

# Her sayfayı JPG olarak kaydet
for i in range(len(doc)):
    page = doc.load_page(i)  # sayfayı yükle
    pix = page.get_pixmap(dpi=300)  # 300 dpi kalite
    output_filename = f"sayfa_{i+1}.jpg"
    pix.save(output_filename)
    print(f"{output_filename} kaydedildi.")
