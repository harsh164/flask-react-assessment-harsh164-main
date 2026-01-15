from .store.comment_repository import CommentRepository
from .store.comment_model import Comment

class CommentWriter:
    @staticmethod
    def create_comment(task_id: str, account_id: str, content: str) -> Comment:
        comment = Comment(task_id=task_id, account_id=account_id, content=content)
        return CommentRepository.create(comment)

    @staticmethod
    def delete_comment(comment_id: str):
        return CommentRepository.delete(comment_id)
