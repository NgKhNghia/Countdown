import base64

input_txt = "icon.txt"
output_ico = "icon.ico"

with open(input_txt, "r", encoding="utf-8") as f:
    txt_data = f.read()

with open(output_ico, "wb") as f:
    f.write(base64.b64decode(txt_data))

print("Done:", output_ico)
