
def PL_TRUE(sentence, model):
    if isinstance(sentence, str):
        return model[sentence]

    if isinstance(sentence, bool):
        return sentence

    operator = sentence[0]

    if operator == 'NOT':
        return not PL_TRUE(sentence[1], model)

    elif operator == 'AND':
        return all(PL_TRUE(s, model) for s in sentence[1:])

    elif operator == 'OR':
        return any(PL_TRUE(s, model) for s in sentence[1:])

    elif operator == 'IMPLIES':
        p = PL_TRUE(sentence[1], model)
        q = PL_TRUE(sentence[2], model)
        return (not p) or q

    elif operator == 'IFF':
        p = PL_TRUE(sentence[1], model)
        q = PL_TRUE(sentence[2], model)
        return p == q

    else:
        raise ValueError("Unknown operator: " + operator)


def TT_ENTAILS(KB, alpha):
    symbols = set()

    def extract_symbols(sentence):
        if isinstance(sentence, str):
            symbols.add(sentence)
        elif isinstance(sentence, tuple):
            for item in sentence[1:]:
                extract_symbols(item)

    for sentence in KB:
        extract_symbols(sentence)

    extract_symbols(alpha)

    symbols = list(symbols)

    return TT_CHECK_ALL(KB, alpha, symbols, {})


def TT_CHECK_ALL(KB, alpha, symbols, model):
    if len(symbols) == 0:
        kb_true = all(PL_TRUE(sentence, model) for sentence in KB)

        if kb_true:
            return PL_TRUE(alpha, model)
        else:
            return True

    else:
        P = symbols[0]
        rest = symbols[1:]

        model_true = model.copy()
        model_true[P] = True

        model_false = model.copy()
        model_false[P] = False

        return (
            TT_CHECK_ALL(KB, alpha, rest, model_true)
            and
            TT_CHECK_ALL(KB, alpha, rest, model_false)
        )


KB = [
    ('IMPLIES', 'P', 'Q'),
    'P'
]

alpha = 'Q'

result = TT_ENTAILS(KB, alpha)

print("Knowledge Base:", KB)
print("Query:", alpha)

if result:
    print("KB entails alpha (TRUE)")
else:
    print("KB does not entail alpha (FALSE)")
