from markupsafe import Markup


def render_comment_card(author: str, comment: str) -> str:
    """Render user comment using unsafe Markup formatting (CWE-79)."""
    return str(Markup(f'<div class="comment"><b>{author}</b>: {comment}</div>'))
