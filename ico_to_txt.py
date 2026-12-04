import base64

input_ico = "icon.ico"
output_txt = "icon.txt"

with open(input_ico, "rb") as f:
    ico_data = f.read()

with open(output_txt, "w", encoding="utf-8") as f:
    f.write(base64.b64encode(ico_data).decode("utf-8"))

print("Done:", output_txt)
