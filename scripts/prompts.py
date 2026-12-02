"""Check the authoring contract on each fenced prompt, in either language."""
import re

RULES = {
    "target": r"site|app|agent|agente|account|conta|php-sobral|rapadura|agenda|meetup|suite|oper[aã]",
    "action boundary": r"\bonly\b|\bnever\b|do not|don.t|without|read.only|apenas|somente|nunca|não|sem |só ",
    "human handoff": r"\bstop\b|hand .{0,7}off|ask me|tell me|hand back|pare\b|peça|me diga|avise|informe|interrompa|which person|who can grant|protected entry link|qual pessoa|quem precisa conced|link protegido",
    "result to report": r"\breport|\bshow|\blist|\bverify|\bconfirm|\bsummari[sz]e|\btell me|return|provide|informe|relat|mostr|list[ae]|verifi|confirm|resum|devolv|diga",
}
CONFIRM = r"(?:my|human|explicit) confirmation|(?:I|I.ve) confirm|(?:ask|wait).{0,30}confirm|minha confirmação|eu confirmar|eu confirme|meu aval|peça.{0,30}confirma"
# Classify by the requested operation at the start. A later read-only preflight
# does not exempt a request to publish, roll back or change settings.
INSPECT = r"^(?:show|read|list|inspect|check|using|restore|plan a publish|prepare a dry-run|mostre|leia|liste|inspecione|verifique|confira|usando|restaure|planeje a publicação|prepare um lote em dry-run)\b"
LIVE = r"before (?:you )?(?:publish|apply|claim|chang)|then (?:publish|apply|run)|antes de (?:publicar|aplicar|reivindicar)|depois (?:publique|aplique)"


def prompt_errors(text):
    missing = [name for name, pattern in RULES.items() if not re.search(pattern, text, re.I)]
    if not re.search(INSPECT, text, re.I) or re.search(LIVE, text, re.I):
        if not re.search(CONFIRM, text, re.I):
            missing.append("human confirmation")
    return missing


def check_source(path):
    fence = re.compile(r"^(`{3,}|~{3,})prompt[ \t]*\n(.*?)^\1[ \t]*$", re.M | re.S)
    for match in fence.finditer(path.read_text()):
        for rule in prompt_errors(match[2].strip()):
            yield f"{path}:{match.string.count(chr(10), 0, match.start()) + 1}: prompt lacks {rule}"
