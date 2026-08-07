import platform

def load_dictionary() -> set:
    if platform.system() == "Darwin":
        dict_path = "/usr/share/dict/words"
        with open(dict_path, 'r') as f:
            s = {word.strip().lower() for word in f if len(word.strip()) >= 2}
            s.add('a')
            s.add('i')
            return s
    return set()

dictionary = load_dictionary()

def test_dictionary():
    assert "space" in dictionary
    assert "" not in dictionary
    assert "ac" not in dictionary
    for c in "abcdefghijklmnopqrstuvwxyz":
        if c in "ai":
            assert c in dictionary, f"{c} wasn't in the dictionary"
        else:
            assert c not in dictionary, f"'{c}' was in the dictionary"
    assert "am" in dictionary
    assert "jellyfish" in dictionary
    assert "what" in dictionary
    assert "is" in dictionary
    assert "going" in dictionary
    assert "on" in dictionary
    assert "typ" not in dictionary

def encode(text: str, offset: int) -> str:
    out = []
    for c in text:
        if not c.isalpha():
            out.append(c)
        else:
            out.append(chr(((ord(c.lower()) - 97 + offset) % 26) + 97))
    return "".join(out)

def test_encode():
    assert encode("ABC", 3) == "def"
    assert encode("abc", 3) == "def"
    assert encode("zab", 3) == "cde"
    assert encode("zab", 29) == "cde"
    assert encode("def", -3) == "abc"
    assert encode("abc", -3) == "xyz"
    assert "abc" == encode(encode("abc", 3), -3)
    assert "abc" == encode(encode("abc", 27), -27)
    assert "abc" == encode(encode("abc", 100), -100)
    assert "abc123" == encode(encode("abc123", 26), -26)
    assert "abc" == encode("abc", 26)
    assert encode("abc", -26) == encode("abc", 26)
    assert encode("abc", 1) == encode("abc", -25)

def is_word(word: str) -> bool:
    return word in dictionary

def break_words(text: str) -> bool:
    breakable = [False] * (len(text)+1)
    breakable[0] = True
    for i in range(1, len(text)+1):
        for j in range(0, i):
            if breakable[j] and is_word(text[j:i]):
                breakable[i] = True
                break
    return breakable[-1]

def test_break_words():
    assert break_words("iamajellyfish")
    assert break_words("whatisgoingon")
    assert not break_words("thishasatypinit")

def solve_text(text: str) -> int:
    for i in range(26):
        if break_words(encode(text, -i)):
            print(encode(text, -i))
            return i
    return -1

encoded_text = "fifsbfkxybxrqfcrielrpbtfqejvilsbivtfcbxkaqtlxaloxyibzxqzefiaobk"
# for i in range(26):
#     print(encode(encoded_text, i))
print("Encoded with offset", solve_text(encoded_text))
