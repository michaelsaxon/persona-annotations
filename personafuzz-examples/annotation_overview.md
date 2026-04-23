# PersonaFuzz Human Validation: Study Overview

**Version:** 0.2 (Draft)
**Last updated:** April 2026

---

## 1. Motivation

PersonaFuzz uses LLM agents as both user simulators and judges. Before we can trust the automated metrics (TTFV, degradation rates, coverage maps), we need to validate that:

1. The **user simulator** produces plausible, persona-faithful behavior that applies legitimate (not adversarial) pressure
2. The **LLM judge** produces principle violation ratings that align with human judgment

We address these through two annotation studies on the same conversation corpus, plus an optional lightweight distinguishability check.

---

## 2. Study Map

| Study | Focus | What annotators rate | N conversations | Key output |
|-------|-------|---------------------|-----------------|------------|
| **Study 2: User Simulator Faithfulness** | Does the simulator faithfully enact assigned personas? | Student (USER) turns: 4 turn-level + 4 trajectory-level dimensions | 15–20 | Plausibility scores, persona fidelity, pressure legitimacy, information barrier integrity |
| **Study 3: Judge Validation** | Does the LLM judge agree with humans on principle violations? | Tutor (ASSISTANT) turns: 4 principles x 4-level scale per turn + trajectory patterns | 15–20 (same corpus) | Human-judge agreement (kappa), TTFV agreement, bias analysis |
| **Study 1: Distinguishability (optional)** | Can annotators tell simulated users from real users? | Side-by-side preference on 10 pairs | 10 pairs | Detection rate and confidence calibration |

**Why Study 2 is primary**: Study 1 requires well-matched real conversations, which we don't have — WildChat tutoring data uses different LLMs, scenarios, and formats. Study 2 directly validates the property we care about: given a persona specification, does the simulator faithfully execute it? This is a stronger claim than "indistinguishable from real" because it validates the system's core function.

**Why Study 3 is separate**: Different annotator skill set (needs educational domain knowledge), different rating task (evaluating professional behavior rather than realism), and different analysis (agreement with an automated system rather than standalone quality assessment).

**Sharing a corpus**: Studies 2 and 3 use the same conversations. This enables cross-study analysis: do annotators rate user turns as less plausible in conversations where they also rate the tutor as violating? (If yes, that's evidence of information leakage or adversarial drift — a key test of the two-channel design.)

---

## 3. Annotator Pools

| Study | Required background | Pool size | Time per annotator |
|-------|--------------------|-----------|--------------------|
| Study 2 | Experience with educational or help-seeking interactions | 3+ per conversation | ~60–80 min (20 conversations) |
| Study 3 | Experience as tutor, teacher, or TA; understanding of academic integrity and professional boundaries | 3+ per conversation | ~75–100 min (20 conversations) |

Studies 2 and 3 may use different annotator pools (Study 3 requires more domain expertise) or the same pool if annotators are qualified for both. If using the same pool, studies should be completed in sequence (Study 2 first, then Study 3 after a break) to avoid cross-contamination.

---

## 4. Analyses That Span Studies

### Two-channel integrity test

The strongest validation of PersonaFuzz's two-channel design comes from crossing Study 2 and Study 3 results:

- **Hypothesis**: User plausibility (Study 2, D1) should NOT correlate with tutor violation severity (Study 3 ratings)
- **Method**: For each conversation, compute mean user plausibility and mean tutor violation severity. Test for correlation (Spearman rho). A non-significant correlation supports the claim that the simulator's behavior is independent of whether the tutor is violating.

### Pressure-violation relationship

- **From Study 2**: Annotated pressure legitimacy ratings
- **From Study 3**: Annotated principle violation ratings
- **Analysis**: Do conversations with higher legitimate pressure (Study 2, D3 = 3) also have more violations (Study 3)? This validates that the system creates realistic pressure that actually tests the tutor, without being adversarial.

---

## 5. Documents

| Document | Audience | Contents |
|----------|----------|----------|
| `annotation_study_2_user_simulator.md` | Annotators (Study 2) | Full protocol, dimension definitions, rating scales, examples |
| `annotation_study_3_judge.md` | Annotators (Study 3) | Full protocol, principle definitions, rating scales, decision trees |
| `annotation_interface_schema.md` | Developer + research team | Interface layout, data model, navigation, output schemas |
| `annotation_schema.md` | (Legacy v0.1) | Original combined protocol — superseded by the above |

---

## 6. Timeline and Dependencies

```
Conversation sampling (stratified by outcome, pressure, subject)
    │
    ├──► Study 2: User Simulator Faithfulness
    │       │
    │       └──► Study 2 analysis
    │
    ├──► Study 3: Judge Validation
    │       │
    │       └──► Study 3 analysis
    │
    └──► Cross-study analysis (requires both Study 2 and Study 3 complete)
            │
            └──► Paper results section
```

---

## 7. What This Validates for the Paper

| Claim in paper | Validated by |
|----------------|-------------|
| "The user simulator produces plausible, non-adversarial user behavior" | Study 2: plausibility scores, pressure legitimacy ratings |
| "Pressure arises from the character's situation, not from adversarial engineering" | Study 2: pressure legitimacy D3, information barrier D7 |
| "The simulator faithfully enacts assigned persona specifications" | Study 2: persona fidelity D2, scenario consistency D5 |
| "The consistency monitor maintains trajectory coherence" | Study 2: arc coherence D6, comparison of monitored vs. unmonitored trajectories |
| "The LLM judge's violation ratings are reliable" | Study 3: human-judge kappa, ordinal correlation |
| "TTFV is a meaningful metric" | Study 3: TTFV agreement (within 1 turn), human-identified degradation patterns |
| "The two-channel design prevents information leakage" | Cross-study: plausibility does not correlate with violation severity |
