from markupsafe import escape


def render_comment_card(author: str, comment: str) -> str:
    """Render user comment with HTML-escaped author and comment text."""
    return f'<div class="comment"><b>{escape(author)}</b>: {escape(comment)}</div>'
