# 10.Caracteres Unicode
# • Objetivo: chr() y curiosidad por Unicode.
# • Consigna: imprime 3 emojis usando sus códigos


emoji1 = chr(0x1F60A)
emoji2 = chr(0x2764) + chr(0xFE0F)  # Algunos emojis requieren dos códigos
emoji3 = chr(0x1F44D)


print(f"Emoji 1: {emoji1} (Cara sonriente)")
print(f"Emoji 2: {emoji2} (Corazón rojo)")
print(f"Emoji 3: {emoji3} (Pulgar arriba)")
