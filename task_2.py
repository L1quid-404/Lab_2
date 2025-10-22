# .bachynskyi_2.1
from googletrans import Translator, LANGUAGES

def TransLate(str, lang):
    translator = Translator()
    result = translator.translate(str, lang)
    print(f'\nТекст до перекладу: {str}')
    print(f'Текст після перекладу: {result.text}')

def LangDetect(txt):
    translator = Translator()
    result = translator.detect(txt)
    print(f'Визначена мова: {result}')

def CodeLang(lang):
    # Переведення у нижній регістр
    input_lang = lang.lower().strip()

    # Якщо lang - це, ймовірно, КОД (наприклад, 'en', 'uk')
    # Перевіряємо, чи є вхідний рядок ключем у словнику LANGUAGES.
    if input_lang in LANGUAGES:
        return LANGUAGES[input_lang].capitalize()

    # Якщо lang - це, ймовірно, НАЗВА (наприклад, 'English', 'Ukrainian')
    # Проходимося по парах (код, назва) у словнику.
    for code, name in LANGUAGES.items():
        if name == input_lang:
            return code

    return f"Не знайдено код/назву для '{lang}'"

text_to_translate = input('Введіть текст для перекладу: ')
destination_lang = input('Введіть мову, на яку потрібно перекласти текст: ')
TransLate(text_to_translate, destination_lang)

lang_before_deection = input('\nВведіть текст, мову якого потрібно визначити: ')
LangDetect(lang_before_deection)

code_lang_example = input('\nВведіть код мови або назву мови: ')
print(f'Код або назва мови, яку повернула функція: {CodeLang(code_lang_example)}')
