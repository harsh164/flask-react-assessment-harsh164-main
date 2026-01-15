from flask import Blueprint, request, jsonify
from uuid import uuid4


class CommentsRestApiServer:
    """
    REST API server for task comments
    """

    # Temporary in-memory storage (can be replaced by DB later)
    COMMENTS = {}

    @staticmethod
    def create():
        comments_blueprint = Blueprint("comments", __name__)

        # Add a comment to a task
        @comments_blueprint.route("/tasks/<task_id>/comments", methods=["POST"])
        def add_comment(task_id):
            data = request.get_json()

            if not data or "text" not in data:
                return jsonify({"message": "Comment text is required"}), 400

            comment_id = str(uuid4())

            comment = {
                "id": comment_id,
                "task_id": task_id,
                "text": data["text"]
            }

            CommentsRestApiServer.COMMENTS[comment_id] = comment
            return jsonify(comment), 201

        # List all comments for a task
        @comments_blueprint.route("/tasks/<task_id>/comments", methods=["GET"])
        def list_comments(task_id):
            task_comments = [
                c for c in CommentsRestApiServer.COMMENTS.values()
                if c["task_id"] == task_id
            ]
            return jsonify(task_comments), 200

        # Update a comment
        @comments_blueprint.route("/comments/<comment_id>", methods=["PUT"])
        def update_comment(comment_id):
            if comment_id not in CommentsRestApiServer.COMMENTS:
                return jsonify({"message": "Comment not found"}), 404

            data = request.get_json()

            if not data or "text" not in data:
                return jsonify({"message": "Comment text is required"}), 400

            CommentsRestApiServer.COMMENTS[comment_id]["text"] = data["text"]
            return jsonify(CommentsRestApiServer.COMMENTS[comment_id]), 200

        # Delete a comment
        @comments_blueprint.route("/comments/<comment_id>", methods=["DELETE"])
        def delete_comment(comment_id):
            if comment_id not in CommentsRestApiServer.COMMENTS:
                return jsonify({"message": "Comment not found"}), 404

            del CommentsRestApiServer.COMMENTS[comment_id]
            return jsonify({"message": "Comment deleted successfully"}), 200

        return comments_blueprint
