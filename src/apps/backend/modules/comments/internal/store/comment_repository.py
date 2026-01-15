from modules.application.repository import Repository
from .comment_model import Comment

class CommentRepository(Repository[Comment]):
    model = Comment
