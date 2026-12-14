"""
_taxonomy_v1.py
Translate a v0.4 label (category/subtype + optional secondary tags) into the three-axis taxonomy v1.0 (see schema/taxonomy_v1.json):
    form    what happened to the text        not_a_change | wording | restructure | rule_content | baseline
    driver  what prompted it                 on_field_play | rule_interaction | external | economic | editorial | unknown | N/A
    origin  endogenous vs exogenous          endogenous_play | endogenous_rulebook | exogenous | mixed | unknown | N/A
The hand-written label modules (labels/p*, n*, q*) keep the v0.4 labeller vocabulary as their input; this module is the single place
where that vocabulary is mapped to the new axes. Origin is derived from driver and can be overridden (labels/axes_overrides.json).
"""

VERSION = "v1.0"
FORM_RANK = {"rule_content": 3, "restructure": 2, "wording": 1, "not_a_change": 0, "baseline": 0}

# v0.4 (category, subtype) -> (form, form_subtype, driver, driver_subtype). form 'auto' = wording if the event is semantic_only else rule_content.
WORDING_SUB = {"wording_only": "minor_rewording", "terminology": "terminology", "terminology_term": "terminology",
               "modal_strength": "modal_strength", "qualifier_scope": "qualifier_scope", "pronoun_gender": "pronoun_gender",
               "clarifying_rewrite": "clarifying_rewrite"}
MAP = {}
for s in ("format_artefact", "cleaning_artefact_numeric", "segmentation_artefact", "ocr_noise", "edition_artefact"):
    MAP[("NOT_A_CHANGE", s)] = ("not_a_change", s, "N/A", "N/A")
for s in ("modal_strength", "qualifier_scope", "pronoun_gender", "terminology_term", "clarifying_rewrite"):
    MAP[("SEMANTIC_WORDING", s)] = ("wording", WORDING_SUB[s], "editorial", "wording")
MAP[("STRUCTURAL", "wording_only")] = ("wording", "minor_rewording", "editorial", "wording")
MAP[("STRUCTURAL", "terminology")] = ("wording", "terminology", "editorial", "wording")
MAP[("STRUCTURAL", "consolidation_merge")] = ("restructure", "merge", "editorial", "consolidation")
MAP[("STRUCTURAL", "reorganisation")] = ("restructure", "reorder", "editorial", "reorganisation")
for s in ("codification_definition", "clarification_umpire_workability", "notes_revision", "documentary_first_appearance",
          "drafting_omission", "elasticity_for_conditions"):
    MAP[("STRUCTURAL", s)] = ("auto", "N/A", "editorial", s)
MAP[("STRUCTURAL", "consequential")] = ("rule_content", "N/A", "rule_interaction", "consequential")
MAP[("RELOCATION", "merge")] = ("restructure", "merge", "editorial", "relocation")
MAP[("RELOCATION", "split")] = ("restructure", "split", "editorial", "relocation")
MAP[("RELOCATION", "pure_relocation")] = ("restructure", "move", "editorial", "relocation")
for s in ("bowling_innovation", "tactic_abuse", "equipment_exploit", "single_incident"):
    MAP[("NOVEL_EVENT", s)] = ("rule_content", "N/A", "on_field_play", s)
for s in ("bowler_batsman_balance", "avoid_draws", "quality_of_play", "fairness_spirit"):
    MAP[("ENJOYMENT", s)] = ("rule_content", "N/A", "on_field_play", s)
for s in ("equipment_manufacture", "pitch_technology", "dress_fashion", "medical_safety", "legal_social"):
    # the labeller vocabulary's pitch_technology is called ground_and_pitch in v1.0 (groundskeeping: preparation, covering, rolling, mowing, non-turf pitches)
    MAP[("EXTERNAL_FORCE", s)] = ("rule_content", "N/A", "external", "ground_and_pitch" if s == "pitch_technology" else s)
for s in ("betting_stakes", "time_saving", "fixtures_scheduling", "professionalism"):
    MAP[("ECONOMY", s)] = ("rule_content", "N/A", "economic", s)
MAP[("UNCATEGORISED", "no_cause_stated")] = ("rule_content", "N/A", "unknown", "no_cause_stated")
MAP[("RENUMBERING", "law_renumbered")] = ("restructure", "renumber", "editorial", "renumbering")
MAP[("BASELINE", "")] = ("baseline", "N/A", "N/A", "N/A")

# origin is derived from driver (and, where the driver is ambiguous, from the driver subtype)
ORIGIN_BY_DRIVER = {"on_field_play": "endogenous_play", "rule_interaction": "endogenous_rulebook", "editorial": "endogenous_rulebook",
                    "external": "exogenous", "economic": "exogenous", "unknown": "unknown", "N/A": "N/A"}
ORIGIN_BY_SUBTYPE = {  # judgement calls: origin left 'unknown' until a human decides
    ("external", "ground_and_pitch"): "endogenous_play",   # the pitch is part of the game, not outside culture (owner decision 2026-12-13); weather/light cases overridden to exogenous
    ("on_field_play", "avoid_draws"): "unknown", ("on_field_play", "quality_of_play"): "unknown", ("editorial", "elasticity_for_conditions"): "unknown"}
# fairness_spirit follows the driver default (endogenous_play): the Spirit of the Game is a norm for how players behave in a match (owner decision 2026-12-12)


def facet(cat, sub, semantic_only):
    """One v0.4 tag -> (form, form_subtype, driver, driver_subtype)."""
    f, fs, d, ds = MAP[(cat, sub or "")]
    if semantic_only and (cat, sub) == ("EXTERNAL_FORCE", "legal_social"):   # gender-neutral drafting recorded as a social force
        return "wording", "pronoun_gender", d, ds
    if f == "auto":
        f = "wording" if semantic_only else "rule_content"
        if f == "wording":
            fs = "minor_rewording"
    return f, fs, d, ds


def origin_of(driver, driver_subtype):
    return ORIGIN_BY_SUBTYPE.get((driver, driver_subtype), ORIGIN_BY_DRIVER[driver])


def translate(cat, sub, sec_cat="", sec_sub="", reloc_sec="", semantic_only=0):
    """Combine the primary tag, the secondary tag and the relocation tag of one event into the v1 fields.
    The facet with the highest form rank (rule_content > restructure > wording > not_a_change) becomes primary, so an event that restructures
    text AND changes a rule is a rule_content event whose form_secondary is restructure; ties keep the original order."""
    facets = [facet(cat, sub, semantic_only)]
    if sec_cat:
        facets.append(facet(sec_cat, sec_sub, 0))
    if reloc_sec:
        facets.append(facet("RELOCATION", reloc_sec, 0))
    order = sorted(range(len(facets)), key=lambda i: (-FORM_RANK[facets[i][0]], i))
    top = facets[order[0]]
    out = dict(form=top[0], form_subtype=top[1], driver=top[2], driver_subtype=top[3],
               form_secondary="", form_secondary_subtype="", driver_secondary="", driver_secondary_subtype="")
    for i in order[1:]:
        g = facets[i]
        if (g[0], g[1]) != (top[0], top[1]) and not out["form_secondary"]:
            out["form_secondary"], out["form_secondary_subtype"] = g[0], g[1]
        if (g[2], g[3]) != (top[2], top[3]) and g[2] != "N/A" and not out["driver_secondary"]:
            out["driver_secondary"], out["driver_secondary_subtype"] = g[2], g[3]
    out["origin"] = origin_of(out["driver"], out["driver_subtype"])
    return out
