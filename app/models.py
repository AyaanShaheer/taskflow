from datetime import datetime, timezone

from .extensions import db


class Task(db.Model):

    # Database table name
    __tablename__ = "tasks"

    # Unique identifier for every task
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # Task title
    title = db.Column(
        db.String(120),
        nullable=False
    )

    # Additional task details
    description = db.Column(
        db.Text,
        nullable=True
    )

    # Task completion status
    completed = db.Column(
        db.Boolean,
        nullable=False,
        default=False
    )

    # Record creation timestamp
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    # Record modification timestamp
    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    def __repr__(self):
        return f"<Task {self.id}: {self.title}>"
