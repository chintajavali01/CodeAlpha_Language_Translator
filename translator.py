from deep_translator import GoogleTranslator

print("=== Language Translation Tool ===")

text = input("Enter text: ")
source = input("Source Language (en, te, hi): ")
target = input("Target Language (en, te, hi): ")

translated = GoogleTranslator(
    source=source,
    target=target
).translate(text)

print("\nTranslated Text:")
print(translated)