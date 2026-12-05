import pytest
import web.commenttree as mod

CASES = [
    ("cmt_indent_level", (1,)),
    ("cmt_insert_parent", (1,)),
    ("cmt_pause_resource", (1,)),
    ("cmt_merge_full", (1,)),
    ("cmt_request_gen", (1,)),
    ("cmt_anchor_stable", (1,)),
    ("load_commenttree", (1,)),
    ("build_commenttree", (1,)),
    ("render_commenttree", (1,)),
    ("validate_commenttree", (1,)),
    ("metrics_commenttree", (1,)),
    ("audit_commenttree", (1,)),
    ("fallback_commenttree", (1,)),
    ("determinism_commenttree", (1,)),
    ("replay_commenttree", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
