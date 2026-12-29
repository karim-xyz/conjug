from en import EnVerb
from fr import VerbeFr

def accumulate(lang, v):
    if lang=="en":
        verb = EnVerb(v)
        return verb.navigate()
    elif lang=="fr":
        verbe = VerbeFr(v)
        return verbe.naviguer()
