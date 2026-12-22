"""Conservative formula checks; consistency is a signal, never a probability.

No paper-specific transcription or benchmark answer is used in this module.
"""
from collections import Counter
import re
import unicodedata

from .errors import PipelineError

REVIEW_VERSION = "formula-review-v1"
STYLES = {"operatorname", "operatorname*", "mathrm", "mathbf", "mathit", "mathsf", "text"}
FUNCTIONS = {"sin", "cos", "tan", "log", "ln", "exp", "min", "max", "lim", "det", "Pr"}
SYMBOLS = {"cdot": "·", "times": "×", "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥",
           "neq": "≠", "infty": "∞", "alpha": "α", "beta": "β", "gamma": "γ",
           "delta": "δ", "epsilon": "ε", "theta": "θ", "lambda": "λ", "mu": "μ",
           "pi": "π", "sigma": "σ", "tau": "τ", "phi": "φ", "omega": "ω",
           "sum": "∑", "prod": "∏", "int": "∫", "partial": "∂", "nabla": "∇"}
SPACING = {"left", "right", "big", "Big", "bigl", "bigr", "quad", "qquad", ",", ";", ":", "!", " "}
FORBIDDEN = r"\\(?:input|include|write|openout|read|usepackage|documentclass|href|url|html|class|style)\b"


def checked_latex(value):
    """Validate transport/syntax only; this function never certifies recognition."""
    if not isinstance(value, str) or not 1 <= len(value.strip()) <= 12000:
        raise PipelineError("VALIDATION_ERROR", "公式识别结果为空或超过长度限制。")
    value = value.strip()
    if re.search(FORBIDDEN, value):
        raise PipelineError("VALIDATION_ERROR", "公式识别包含不支持的非数学指令。")
    depth = 0
    for token in re.findall(r"\\[{}]|[{}]", value):
        if token == "{":
            depth += 1
        elif token == "}":
            depth -= 1
        if depth < 0:
            break
    if depth != 0:
        raise PipelineError("VALIDATION_ERROR", "公式识别的括号结构不完整，请对照原图核对。")
    return value


def canonical_latex(value):
    """Presentation-only normalization, preserving script binding and operators.

    This is a bounded supported subset, not a general TeX engine or algebra solver.
    Unsupported constructs are rejected for automatic adoption.
    """
    value = checked_latex(value)
    tokens = re.findall(r"\\[A-Za-z]+\*?|\\.|[^\s]", value)
    position, environments = 0, []

    def argument():
        nonlocal position
        if position >= len(tokens) or tokens[position] in ("}", "^", "_", "&", r"\\"):
            raise ValueError("MISSING_ARGUMENT")
        if tokens[position] == "{":
            position += 1
            return sequence(True)
        return atom()

    def atom():
        nonlocal position
        token = tokens[position]
        position += 1
        if token == "{":
            return sequence(True)
        if token in ("^", "_"):
            script = argument()
            if not script:
                raise ValueError("EMPTY_SCRIPT")
            return token + "(" + script + ")"
        if token == "&":
            return ""
        if token == r"\\":
            return "\n"
        if token.startswith("\\"):
            command = token[1:]
            if command in STYLES:
                return argument()
            if command in SPACING:
                return ""
            if command in ("frac", "dfrac", "tfrac"):
                numerator, denominator = argument(), argument()
                if not numerator or not denominator:
                    raise ValueError("EMPTY_FRACTION")
                return "(" + numerator + ")/(" + denominator + ")"
            if command == "sqrt":
                if position < len(tokens) and tokens[position] == "[":
                    raise ValueError("UNSUPPORTED_ROOT_INDEX")
                radicand = argument()
                if not radicand:
                    raise ValueError("EMPTY_ROOT")
                return "√(" + radicand + ")"
            if command in ("begin", "end"):
                name = argument()
                if name not in ("aligned", "align", "align*", "equation", "equation*", "gathered"):
                    raise ValueError("UNSUPPORTED_ENVIRONMENT")
                if command == "begin":
                    environments.append(name)
                elif not environments or environments.pop() != name:
                    raise ValueError("MISMATCHED_ENVIRONMENT")
                return ""
            if command in FUNCTIONS:
                return command
            if command in ("dots", "ldots"):
                return "..."
            if command in SYMBOLS:
                return SYMBOLS[command]
            if command in ("_", "%", "#", "$"):
                return {"_": "＿"}.get(command, command)
            if command in ("{", "}"):
                return command
            raise ValueError("UNSUPPORTED_COMMAND")
        if token == "}":
            raise ValueError("UNEXPECTED_BRACE")
        return token

    def sequence(group=False):
        nonlocal position
        output = []
        while position < len(tokens):
            if tokens[position] == "}":
                if not group:
                    raise ValueError("UNEXPECTED_BRACE")
                position += 1
                return "".join(output)
            output.append(atom())
        if group:
            raise ValueError("UNCLOSED_GROUP")
        return "".join(output)

    result = sequence().strip("\n")
    if environments:
        raise ValueError("UNCLOSED_ENVIRONMENT")
    stack = []
    for character in result:
        if character in "([{":
            stack.append(character)
        elif character in ")]}":
            if not stack or stack.pop() != {")": "(", "]": "[", "}": "{"}[character]:
                raise ValueError("UNBALANCED_DELIMITERS")
    if stack:
        raise ValueError("UNBALANCED_DELIMITERS")
    if re.search(r"(\S{1,12})\1{8,}", result) or result.endswith(("+", "-", "=", "/", "·", "×")):
        raise ValueError("REPETITION_OR_TRUNCATION")
    return result


def source_glyphs(value):
    """Glyph multiset only: detects missing/extra symbols, not 2-D math semantics."""
    value = unicodedata.normalize("NFKC", value).replace("−", "-")
    return Counter(c for c in value if c.isalnum() or c in "+-=·×≤≥≠∑∏∫∂∇")


def _align_lowered_run(latex, scripts):
    """Repair at most one simple subscript, at a matching native base and ordinal."""
    if not isinstance(latex, str) or len(latex) > 12000 or re.search(FORBIDDEN, latex):
        return None
    slots = list(re.finditer(r'(?<!\\)_\{', latex))
    if not slots or len(slots) != len(scripts):
        return None
    repairs = []
    for slot, native in zip(slots, scripts):
        base = latex[:slot.start()].rstrip(' }')
        if not base or base[-1] != native['base'] or not re.fullmatch(r'[A-Za-z0-9]{1,16}', native['value']):
            return None
        # A stray backslash before a closing brace can swallow the group terminator.
        depth = 1
        for i in range(slot.end(), min(len(latex), slot.end()+80)):
            depth += (latex[i] == '{') - (latex[i] == '}')
            if depth == 0:
                break
        if depth:
            return None
        body = latex[slot.end():i]
        if not re.fullmatch(r'[a-zA-Z0-9{}_\s\\]*', body):
            return None
        try:
            if canonical_latex(body) == native['value']:
                continue
        except (PipelineError, ValueError):
            pass
        repairs.append((slot.end(), i, native['value']))
    if len(repairs) == 1:
        start, stop, word = repairs[0]
        return latex[:start] + word + latex[stop:]
    return None


def assess_formula(passes, source_text, native_subscripts=None):
    reasons, groups = [], {}
    if not isinstance(passes, list) or len(passes) > 12:
        passes = []
    if not isinstance(source_text, str):
        source_text = ""
    views = []
    for row in passes:
        if not isinstance(row, dict):
            views.append({"view": None, "syntax_valid": False})
            continue
        try:
            normalized = canonical_latex(row.get("latex"))
            groups.setdefault(normalized, []).append(row)
            views.append({"view": row.get("view"), "syntax_valid": True})
        except (PipelineError, ValueError, TypeError):
            views.append({"view": row.get("view"), "syntax_valid": False})
    winner = max(groups, key=lambda key: len(groups[key]), default=None)
    agreeing = groups.get(winner, [])
    # Repeated copies of one view never count as repeated inference.
    distinct_views = {r.get("view") for r in agreeing if r.get("view") in {"expanded", "tight", "review"}}
    if len(distinct_views) < 2:
        reasons.append("INSUFFICIENT_VIEW_AGREEMENT")
    if not source_text or not source_glyphs(source_text):
        reasons.append("NO_NATIVE_SOURCE_GLYPHS")
    elif winner is None or source_glyphs(winner) != source_glyphs(source_text):
        reasons.append("SOURCE_GLYPH_MISMATCH")
    if reasons and native_subscripts and source_text:
        repaired = []
        for row in passes:
            if isinstance(row, dict):
                latex = _align_lowered_run(row.get('latex'), native_subscripts)
                if latex:
                    repaired.append({**row, 'latex': latex})
        # Require distinct crops to agree on everything outside the repaired slot.
        # The same syntax and whole-expression native glyph checks still apply.
        if len(repaired) >= 2:
            review = assess_formula(repaired, source_text)
            if review['status'] == 'recognized_checked':
                review['validation'].update(original_reasons=reasons, original_views=views,
                                            total_views=len(passes), native_subscripts=native_subscripts)
                review['confidence']['basis'] = 'native_subscript_geometry_and_crop_consensus'
                review['notice'] = '根据原文字符位置校正了一处下标。多次裁切结果一致，数学含义仍需核对。'
                return review
    accepted = not reasons
    return {
        "review_version": REVIEW_VERSION, "status": "recognized_checked" if accepted else "unrecognized",
        "latex": agreeing[0]["latex"].strip() if accepted else "",
        "confidence": {"level": "checked" if accepted else "low", "probability": None,
                       "basis": "syntax_crop_consistency_native_glyphs"},
        "validation": {"reasons": reasons, "agreeing_views": len(distinct_views),
                       "total_views": len(passes), "views": views,
                       "native_source_available": bool(source_text),
                       "mathematical_semantics_verified": False},
        "answer_eligible": False,
        "notice": ("不同裁切识别一致且原生字符核对通过；这不是数学语义正确率，公式不自动进入答案。"
                   if accepted else "未识别：公式校验不足，未作为答案依据；请核对原图。"),
    }


def suspected_formula(text, kind=None):
    if kind == "formula":
        return True
    if re.search(
            r"\\(?:frac|dfrac|tfrac|sqrt|sum|int|prod|begin|operatorname|mathrm|mathbf|mathit)\b"
            r"|\\[\[(]|\$\$|(?<!\\)\$[^$\n]+(?<!\\)\$", text):
        return True
    for line in text.splitlines():
        if len(line) <= 300 and "=" in line and re.search(r"[_^]|[∑∫√]", line):
            # Ordinary long prose with an inline identifier is not a display formula.
            if len(re.findall(r"[A-Za-z]{4,}", line)) <= 5:
                return True
        if re.search(r"^\s*[A-Za-z]+\([^=\n]{1,30}\)\s*=", line):
            return True
        if (len(line) <= 300 and re.match(r"^\s*[A-Za-z][A-Za-z0-9_ {}^()]*\s*=", line)
                and re.search(r"=.*[+*/·√]", line) and len(re.findall(r"[A-Za-z]{4,}", line)) <= 5):
            return True
    return False


def filter_formula_evidence(bundles, candidates, *, layout_pages=()):
    """No unreviewed formula reconstruction is used as QA evidence.

    Original parser records and machine candidates remain available in the reader.
    Even checked automatic candidates are not source-reviewed math statements.
    """
    chunks = {(c["paper_id"], c["chunk_id"]): c for b in bundles for c in b["chunks"]}
    metadata = {b["paper_meta"]["id"]: b["paper_meta"] for b in bundles}
    boxes = {}
    for page in layout_pages:
        meta = metadata.get(page.get("paper_id"))
        if meta and page.get("file_hash") == meta["file_hash"]:
            boxes.setdefault((meta["id"], page["page_number"]), []).extend(
                r["bbox"] for r in page["regions"] if r["label"] == "formula")
    kept, blocked = [], []
    for row in candidates:
        anchor = row["anchor"]
        chunk = chunks.get((anchor["paper_id"], anchor["chunk_id"]))
        layout_formula = False
        if chunk and chunk.get("bbox"):
            a = chunk["bbox"]
            for b in boxes.get((chunk["paper_id"], chunk["page_number"]), []):
                overlap = max(0, min(a[2], b[2])-max(a[0], b[0])) * max(0, min(a[3], b[3])-max(a[1], b[1]))
                if overlap / max(1e-12, min((a[2]-a[0])*(a[3]-a[1]), (b[2]-b[0])*(b[3]-b[1]))) >= .5:
                    layout_formula = True
                    break
        if layout_formula or suspected_formula(row["quote"], chunk["type"] if chunk else row.get("record_type")):
            blocked.append({"paper_id": anchor["paper_id"], "chunk_id": anchor["chunk_id"],
                            "reason": "UNVERIFIED_FORMULA", "label": "未识别"})
        else:
            kept.append(row)
    return kept, blocked
