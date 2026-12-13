from .pipeline import Draft, StagePlan, Step

ACTIVE_PLAN = StagePlan(
    drafts=(
        # one plain draft: with a single draft the draft select, the critique and the merge do not run
        Draft(start='plain', model='gpt-6.2-sol', effort='high'),
    ),
    steps=(
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), focus=('materials', 'shape'), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), focus=('materials', 'shape'), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'max'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        # rounds 14-17: four more patch rounds, each kept only if the left front view judges it no worse
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
    keep_dark=True,
)


# rounds 3 and 5: a short guide to which differences from the photo matter most
from dataclasses import replace as _replace
from .prompts import PLAYBOOK as _PLAYBOOK
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_replace(step, nudge=step.nudge + _PLAYBOOK) if index in (2, 4) else step
                                               for index, step in enumerate(ACTIVE_PLAN.steps)))


# rounds 18-19: two more patch rounds after round 17, as rounds 14-17 (detail nudge, left-only gate); each runs only while its
# rewrite and gate ask fit the budget at their worst case with the end reserve and two calls kept (pipeline.run_tail); the
# planner does not see them, so rounds 1-17 are planned and run as before
ACTIVE_PLAN = _replace(ACTIVE_PLAN, tail=(ACTIVE_PLAN.steps[-1],) * 2)

# la (port_la.py): rounds 7 and 9 as gpt-6.2-astra high SEARCH/REPLACE detail edits that keep every part; no Sol fallback
_LA_NUDGE = ' This is a careful edit, not a rebuild: never remove, merge or simplify any part the module has now; every part that exists before this edit must still exist after it. Fix the details part by part where the module differs from the photo (small part shapes, edges and rims, holes, joints, trims, text and surface detail), each with a small SEARCH/REPLACE edit.'
_LA = list(ACTIVE_PLAN.steps)
for _i in (6, 8):
    assert _LA[_i].rewrites and _LA[_i].nudge, _i
    _LA[_i] = _replace(_LA[_i], rewrites=(("gpt-6.2-astra", "high"),), fallback=None, patch=True,
                       nudge=_LA_NUDGE + _LA[_i].nudge)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_LA))

# p14 (port_p14.py, user order 12-13): plan 14 rounds instead of 17; budget-only tail kept
_P14 = 14
assert len(ACTIVE_PLAN.steps) >= _P14
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=ACTIVE_PLAN.steps[:_P14])

# Rounds 2 and 5 fixed at Sol xhigh, not gpt-6-astra (user order 12-13)
_R25 = list(ACTIVE_PLAN.steps)
for _i in (1, 4):
    assert _R25[_i].rewrites[0][0] == 'gpt-6-astra', _i
    _R25[_i] = _replace(_R25[_i], rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_R25))
