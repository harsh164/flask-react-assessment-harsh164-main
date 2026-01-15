from .store.comment_repository import CommentRepository

class CommentReader:
    @staticmethod
    def get_comments_by_task(task_id: str):
        return CommentRepository.find_many({"task_id": task_id})
