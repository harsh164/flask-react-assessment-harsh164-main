from .internal.comment_writer import CommentWriter
from .internal.comment_reader import CommentReader

class CommentService:
    @staticmethod
    def create(task_id, account_id, content):
        return CommentWriter.create_comment(task_id, account_id, content)

    @staticmethod
    def get_by_task(task_id):
        return CommentReader.get_comments_by_task(task_id)

    @staticmethod
    def delete(comment_id):
        return CommentWriter.delete_comment(comment_id)
